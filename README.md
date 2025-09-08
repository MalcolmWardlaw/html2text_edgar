# html2text_edgar

This is a fork of [html2text](https://github.com/Alir3z4/html2text) with some minor edits to better handle html documents filed with the SEC through SEC Edgar.

Blockquote handling has been simplified, as it makes text wrapping difficult. HTML character and entity references have been made more robust so as to handle oddities where invalid or non-printing characters get referenced. This handling also crushes a number of badly formatted characters. It also contains handlers which assume Windows-1252 for any references to the upper 128 bytes, which was extremely common for most filings until recently.

