<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# unicode_segmentation

**Boundaries of visible characters, words and sentences**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

[العربية](../../README.md) · **English**

</div>

What a reader sees as one character can be several code points, such as a letter with its marks or a joined emoji. This package finds where a visible character, a word and a sentence end. The data is Unicode 18.0.

## Features

- Boundaries of visible characters (grapheme clusters)
- Boundaries of words
- Boundaries of sentences
- Positions in code points or in bytes
- Passes every case of the official Unicode test files

## Installation

With [Supax](https://github.com/sultan-language/supax), in the project's directory:

```sh
supax add unicode_segmentation
```

## Modules

| Module | Arabic name | Contents |
|---|---|---|
| `unicode_segmentation` | `تقطيع_يونيكود` | Everything in the package |
| `unicode_segmentation.grapheme` | `تقطيع_يونيكود.عناقيد` | Visible character boundaries |
| `unicode_segmentation.word` | `تقطيع_يونيكود.كلمات` | Word boundaries |
| `unicode_segmentation.sentence` | `تقطيع_يونيكود.جمل` | Sentence boundaries |

## Notes

- Zero and the length of the text are always boundaries, except in an empty text.
- Word boundaries follow the default rules, which do not split languages written without spaces.

## License

The code is under [MIT](../../LICENSE); the tables and the test files from Unicode are under [Unicode-3.0](../../LICENSE-UNICODE).
