# xl-case

Case conversion for [xlang](https://github.com/hasirciogluhq/xlang): `parseHTTPUrl` to `parse_http_url`, `user_name` to
`userName`, `the quick fox` to `The Quick Fox`. It knows the letters of every alphabet, and the Turkish `i`.

[![ci](https://github.com/hasirciogluhq/xl-case/actions/workflows/ci.yml/badge.svg)](https://github.com/hasirciogluhq/xl-case/actions/workflows/ci.yml)

## Install

```bash
xl pkg add github.com/hasirciogluhq/xl-case
xl pkg install
```

## Usage

```xlang
from "std" import println
from "github.com/hasirciogluhq/xl-case" import camelCase, snakeCase, convert, Case, Language

@entry fn main() -> i32 {
    println("{}", &camelCase("user_profile image"))                             // userProfileImage
    println("{}", &snakeCase("parseHTTPUrl"))                                   // parse_http_url
    println("{}", &convert("istanbul", Case.Title, Language.Turkish))           // İstanbul
    return 0
}
```

| Function | `Case` | `parseHTTPUrl` becomes |
|---|---|---|
| `camelCase` | `Camel` | `parseHttpUrl` |
| `pascalCase` | `Pascal` | `ParseHttpUrl` |
| `snakeCase` | `Snake` | `parse_http_url` |
| `kebabCase` | `Kebab` | `parse-http-url` |
| `constantCase` | `Constant` | `PARSE_HTTP_URL` |
| `trainCase` | `Train` | `Parse-Http-Url` |
| `dotCase` | `Dot` | `parse.http.url` |
| `pathCase` | `Path` | `parse/http/url` |
| `titleCase` | `Title` | `Parse Http Url` |
| `sentenceCase` | `Sentence` | `Parse http url` |

- `convert(s, case)` does the same with the case as a value, and `convert(s, case, language)` with the rules of a language.
- `isCase(s, case)` tells whether `s` is already written that way.
- `words(s)` gives the words `s` consists of, as they are written.
- `upperCase(s)` and `lowerCase(s)` change every letter and keep the rest. Both take a language too.

### Turkish

`i` and `İ`, `ı` and `I` are pairs only in Turkish and Azerbaijani, so say so: `upperCase("iğne", Language.Turkish)` is `İĞNE`,
`upperCase("iğne")` is `IĞNE`. Use the default for names in code, whatever language they are in.

### Where words end

- before anything that is no letter or digit, which is left out: `foo_bar`, `foo-bar`, `foo bar`
- before an upper case letter after a lower case one: `foo|Bar`
- before the last of several upper case letters when a lower case one follows: `XML|Http`

Digits belong to the word they stand in: `utf8|Decode`, `HTML5|Parser`. An apostrophe parts nothing; Title and Sentence keep it
(`Don't Stop`), the other cases leave it out (`dont_stop`).

## Development

```bash
xl test                          # unit tests
xl run examples/demo.xl          # the examples above
test/run.sh <xlc> <stdlib dir>   # what CI runs
python3 scripts/table.py         # writes table.xl, the upper and lower case of the letters
```

CI runs the tests on Linux (x86-64, arm64) and Windows x86-64 with the newest `xlc` and stdlib releases.

Releases are made by [release-please](https://github.com/googleapis/release-please) from
[Conventional Commits](https://www.conventionalcommits.org/) on `main`. Merging its release pull request writes `CHANGELOG.md`, tags
the commit and creates the GitHub release.

## License

Apache 2.0
