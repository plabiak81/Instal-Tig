#!/usr/bin/env python3
"""Regression checks for rurociagi-technologiczne.html, no dependencies."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'rurociagi-technologiczne.html'
EXPECTED_CANONICAL = 'https://<scrubbed-url-domain>/Instal-Tig/rurociagi-technologiczne.html'

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.stack = []
        self.errors = []
        self.scripts = []
        self.in_script = False
        self.script_text = ''
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_script = True
            self.script_text = ''
        if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag == 'script' and self.in_script:
            self.scripts.append(self.script_text)
            self.in_script = False
        if tag not in self.stack:
            self.errors.append('Unexpected closing tag: ' + tag)
        elif self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append('Misnested closing tag: ' + tag + '; open: ' + self.stack[-1])
            self.stack.pop(self.stack.index(tag))
    def handle_data(self, data):
        if self.in_script:
            self.script_text += data

class SeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding='utf-8')
        cls.doc = Document()
        cls.doc.feed(cls.html)
        cls.doc.close()
    def attrs(self, tag):
        return [a for t,a in self.doc.tags if t == tag]
    def test_html_nesting(self):
        self.assertEqual(self.doc.errors, [])
        self.assertEqual(self.doc.stack, [])
    def test_title_h1_and_description(self):
        self.assertEqual(len(re.findall(r'<title\b', self.html, re.I)), 1)
        self.assertEqual(len(self.attrs('h1')), 1)
        descriptions = [x for x in self.attrs('meta') if x.get('name') == 'description']
        self.assertEqual(len(descriptions), 1)
        self.assertGreater(len(descriptions[0].get('content','')), 50)
    def test_canonical_and_social_url(self):
        canonicals = [x.get('href') for x in self.attrs('link') if x.get('rel') == 'canonical']
        self.assertEqual(canonicals, [EXPECTED_CANONICAL])
        og_urls = [x.get('content') for x in self.attrs('meta') if x.get('property') == 'og:url']
        self.assertEqual(og_urls, [EXPECTED_CANONICAL])
    def test_indexable(self):
        robots = [x.get('content','').lower() for x in self.attrs('meta') if x.get('name','').lower() in ('robots','googlebot')]
        self.assertFalse(any('noindex' in x or 'nofollow' in x for x in robots))
    def test_jsonld(self):
        self.assertTrue(self.doc.scripts, 'Missing JSON-LD')
        objects = [json.loads(x) for x in self.doc.scripts]
        self.assertTrue(all(o.get('@context') == 'https://<scrubbed-url-domain>' for o in objects))
        all_nodes = [node for o in objects for node in o.get('@graph', [o])]
        types = [node.get('@type') for node in all_nodes]
        self.assertIn('Service', types)
        self.assertIn('BreadcrumbList', types)
    def test_new_section_and_cta(self):
        self.assertIn('id="prefabrykacja-montaz"', self.html)
        self.assertIn('Prefabrykacja i montaż rurociągów technologicznych', self.html)
        self.assertIn('Jakie informacje są potrzebne do wyceny rurociągu?', self.html)
        for href in ('spawanie-tig.html', 'instalacje-dla-mleczarni.html', 'wycena.html'):
            self.assertIn('href="'+href+'"', self.html)
    def test_local_links_and_images(self):
        for tag,attr in [('a','href'),('img','src'),('script','src'),('link','href')]:
            for item in self.attrs(tag):
                value = item.get(attr, '')
                if not value or value.startswith(('#','tel:','mailto:','data:','javascript:')) or urlparse(value).scheme:
                    continue
                target = (ROOT / value.split('#')[0].split('?')[0])
                self.assertTrue(target.exists(), f'Missing local resource: {value}')
        for img in self.attrs('img'):
            self.assertTrue(img.get('alt') is not None, f'Image missing alt: {img.get("src")}')
    def test_no_scrubbed_or_placeholder_urls(self):
        self.assertNotIn('scrubbed-url-domain', self.html)
        self.assertNotIn('example.com', self.html)

if __name__ == '__main__':
    unittest.main(verbosity=2)
