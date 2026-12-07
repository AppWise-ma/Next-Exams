# Compatibility

## Requirements

| Requirement | Detail |
|---|---|
| **Joomla** | 4.4, 5.x or 6.x |
| **PHP** | 8.1 or later |
| **Database** | MySQL or MariaDB |
| **PostgreSQL** | Not supported. Next Exams ships a MySQL schema only |
| **PHP extensions for certificates** | `mbstring`, `dom` and `iconv`, required by the bundled PDF renderer |
| **PHP extension for certificate QR codes** | `gd` recommended; without it the QR falls back to SVG |
| **PHP extension for LTI 1.3** | `openssl` |
| **PHP extension for QTI and Moodle XML import** | `simplexml` |
| **HTTPS** | Strongly recommended |

Joomla 4.4 reached end of life in October 2025. It is supported for sites that have not yet migrated, but Joomla 5 or 6 is the better home for a new install.

## Updates

New versions are reported through Joomla's own update system, under **System → Update → Extensions**. If your licence requires a download key, enter it under **System → Update → Update Sites**. See [Installation](../installation.md).

## Licence

GNU General Public License v2 or later.
