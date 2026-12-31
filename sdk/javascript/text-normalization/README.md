# POS AI Normalizer

Dependency-free offline text normalization
SDK for POS applications.

## Features

- Unicode NFC normalization
- English case normalization
- Myanmar digit conversion
- Whitespace normalization
- Measurement unit formatting

## Installation

```bash
npm install ./pos-ai-normalizer-0.1.0.tgz
```

## Usage

```javascript
import { normalizeText } from "pos-ai-normalizer";

const result = normalizeText("ကိုကာကိုလာ ၅၀၀ML");

console.log(result);
// ကိုကာကိုလာ 500 ml
```

## Runtime Requirements

- No internet connection required
- No Python runtime required
- No backend server required
- No external dependencies

## Limitations

- Zawgyi conversion is not supported yet.
- Preserve original product names.
- Do not normalize barcodes, SKUs or product IDs.
- React Native device compatibility requires testing.