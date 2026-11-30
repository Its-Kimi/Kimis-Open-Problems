# SPDX-License-Identifier: Apache-2.0
import unittest
from paper_metadata import parse_metadata

class PaperMetadataTests(unittest.TestCase):
    def source(self, authors, category='Research article'):
        return f'# A theorem\n\n{authors} | 30 November 2026 | {category}\n'

    def test_one_author_two_profiles(self):
        title, authors, date, category = parse_metadata(self.source(
            'Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin))'))
        self.assertEqual(authors, [('Kimi', [('GitHub','https://github.com/Its-Kimi'),
                                           ('X/Twitter','https://x.com/KimiKnowsNothin')])])
        self.assertEqual(category, 'Research article')

    def test_multiple_authors_optional_profiles(self):
        _, authors, _, category = parse_metadata(self.source(
            'Ada; Emmy ([ORCID](https://orcid.org/example))', 'Combinatorics'))
        self.assertEqual(authors, [('Ada',[]), ('Emmy',[('ORCID','https://orcid.org/example')])])
        self.assertEqual(category, 'Combinatorics')

    def test_fail_closed(self):
        for authors in ('[Kimi](https://github.com/Its-Kimi) · [@Kimi](https://x.com/Kimi)',
                        'Kimi (GitHub)', 'Kimi; Kimi', 'Kimi ([GitHub](http://example.org))'):
            with self.subTest(authors=authors), self.assertRaises(ValueError):
                parse_metadata(self.source(authors))
        with self.assertRaises(ValueError):
            parse_metadata(self.source('Kimi', ''))

if __name__ == '__main__':
    unittest.main()
