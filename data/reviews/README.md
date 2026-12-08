# Messy product reviews

`messy_reviews.csv` is a small, deliberately messy file of **60 product reviews for 4 products**, for the Launchpad task that cleans it with string methods and collections. Real data usually looks like this before anyone can use it.

**Every review is made up** for the kit. There are no names, emails or other personal data in it.

## Get it

After you have cloned the kit:

```bash
cp ~/genai-kit/data/reviews/messy_reviews.csv .
```

## The columns

The file is UTF-8 without a byte order mark, with LF line endings and a header row:

| Column | What it holds |
|---|---|
| `review_id` | `r001` to `r060`, unique |
| `product` | The product name, as the person typed it |
| `rating` | The star rating, as the person typed it |
| `text` | The review |

Read it with `csv.DictReader` and `open("messy_reviews.csv", encoding="utf-8", newline="")`.

## The mess

What is wrong with it, in words (finding and fixing it is your task):

- **Product names in 2 to 4 spellings each**: extra spaces inside and around the name, and mixed upper and lower case. There are only 4 products.
- **Ratings in many forms**: plain digits, digits with spaces around them, digits with a decimal point, digits followed by `star` or `stars`, number words, and star characters (`★`). Some ratings cannot be read at all: an empty cell, a number outside 1 to 5, or text that is not a rating.
- **Duplicates**: a few reviews were sent twice. The copy has a different `review_id` and differs only in upper and lower case or extra spaces in the product or the text; its rating may differ too.
- **Emoji** in some texts.
- **Commas inside texts**: those texts are in double quotes, as CSV requires. Splitting a line on `,` by hand breaks them; the `csv` module reads them correctly.

The cleaned numbers (rows kept, duplicates, ratings that could not be read, the count and average per product) are for you to find; your mentor has them.

## Licence

Made up by the kit and under the kit's MIT licence.
