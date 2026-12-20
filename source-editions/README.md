# Reference edition status

**[Doc link](https://github.com/brando90/rl-notes/blob/main/source-editions/README.md)**

**TLDR** The [book](../book/main.tex) builds independently. All three complete reference editions remain pending under the [source review](../sources/permissions.md).

| Source key | Next check |
| --- | --- |
| `sutton-barto` | Identify the exact PDF revision and its reuse notice. |
| `hamid-rl` | Establish permission for a faithful edition of the shorter notes. |
| `hamid-deep` | Establish permission separately for the longer notes. |

Keep local downloads under the ignored `sources/local/` directory. For a file acquired from a verified URL, run the following from the repository root with the actual source key, local PDF, URL and retrieval date.

```sh
python scripts/record_source.py "$key" "$pdf" --url "$url" --retrieved "$date"
```

Review the output before updating the [manifest](../sources/manifest.yaml). Record the exact edition, evidence for permitted uses, mathematical and typographic checks, and any omissions. For a permitted conversion verify equations, ordering, cross-references, figures and page coverage against the original. Keep the independent explanations and corrections in the book.
