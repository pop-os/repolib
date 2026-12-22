#!/usr/bin/python3

"""
Copyright 2026 System76
All rights reserved.

This file is part of RepoLib.

RepoLib is free software: you can redistribute it and/or modify
it under the terms of the GNU Lesser General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

RepoLib is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License
along with RepoLib.  If not, see <https://www.gnu.org/licenses/>.
"""

import unittest

from .. import system, util


class FileTestCase(unittest.TestCase):
    def setUp(self):
        util.set_testing()
        util.SOURCES_DIR.mkdir(parents=True)

    def test_multiple_stanzas_stay_separate(self):
        path = util.SOURCES_DIR / 'ubuntu.sources'
        path.write_text(
            'Types: deb\n'
            'URIs: http://archive.ubuntu.com/ubuntu/\n'
            'Suites: noble noble-updates\n'
            'Components: main\n'
            '\n'
            'Types: deb\n'
            'URIs: http://security.ubuntu.com/ubuntu/\n'
            'Suites: noble-security\n'
            'Components: main\n'
            '\n'
            'Enabled: no\n'
            'Types: deb\n'
            'URIs: http://archive.ubuntu.com/ubuntu/\n'
            'Suites: noble-proposed\n'
            'Components: main\n'
        )
        contents = path.read_text()

        system.load_all_sources()

        self.assertEqual(path.read_text(), contents)
        self.assertEqual(
            list(util.sources), ['ubuntu', 'ubuntu-1', 'ubuntu-2']
        )
        archive, security, proposed = util.sources.values()
        self.assertEqual(archive.uris, ['http://archive.ubuntu.com/ubuntu/'])
        self.assertEqual(archive.suites, ['noble', 'noble-updates'])
        self.assertEqual(security.uris, ['http://security.ubuntu.com/ubuntu/'])
        self.assertEqual(security.suites, ['noble-security'])
        self.assertTrue(security.enabled.get_bool())
        self.assertEqual(proposed.suites, ['noble-proposed'])
        self.assertFalse(proposed.enabled.get_bool())
