# Reproduce the advantage comparison

Answer the [question](prompts/00_request.md) as an optional worked note in BMG–SB–H notation. Start from the joint law, show why a baseline works, compare conditional expected advantage to the actual sampled weights and separate mean subtraction from standardization. Use finite group examples, an adverse case and complete linked solutions. Identify the exact objective, sampling policy and loss reduction for any implementation claim. Check Chapter 8 and the [protocol](../PROTOCOL.md). Keep both books intact.

Run [the exact and numerical checks](verify.py) and [publication checks](check_publication.py). Build as described in [results](../results.md). Review the fixed revision using [the same prompt](prompts/01_review.md) in independent checkouts. Record missing reviews.
