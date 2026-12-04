# Global manufacturers, store locations and investors in Python

Search and download three of SpecStream's ready datasets from Python, with the source of every row:

* **412,359 manufacturers, wholesale suppliers and exporters** in 198 countries and 35 trades, 404,967 of them with a phone number: [manufacturer data](https://specstream.ai/supply-chain-manufacturer-data)
* **1,002,846 chain store locations of 2,437 brands in 11 countries** outside the United States (Japan, France, the United Kingdom, Germany, India, Italy, Canada, Spain, Australia, Brazil and the Netherlands), plus 1,065,546 US locations of 1,451 brands, each read from the brand's own store locator: [store location data](https://specstream.ai/retail-store-locations-data)
* **6,791 investment firms that manage private funds**, among them 1,627 venture capital firms, 2,182 private equity firms and 1,794 hedge fund managers, with 127,120 private funds and 223,751 Form D filings, each from SEC filings: [investor data](https://specstream.ai/vc-pe-investor-data)

Counts as published on each page on December 4, 2026. Every dataset is split into lists by country, region, trade or brand, and each list has its own row count and price.

## Run it

```bash
git clone https://github.com/specstream/global-manufacturers-retail-locations-python
cd global-manufacturers-retail-locations-python

python datasets.py starter                                   # no key, free: 10 newest rows of each dataset as CSV
python datasets.py search "industrial machinery manufacturers"
python datasets.py sample /data/global-store-locations/spain/decathlon

export SPECSTREAM_API_KEY=your_key
python datasets.py rows /data/investors/venture-capital-firms --max-cents 0     # prices the rows, spends nothing
python datasets.py rows /data/investors/venture-capital-firms --max-cents 500   # up to $5 of rows
```

`starter` prints, on December 4, 2026:

```
manufacturers    Manufacturers, suppliers and exporters in Germany: 42,654 rows, whole list $506.54; sample in samples/manufacturers.csv
store_locations  Decathlon locations in France: 335 rows, whole list $15.00; sample in samples/store_locations.csv
investors        Venture capital firms: 1,627 rows, whole list $29.00; sample in samples/investors.csv
```

`search` reads the catalog of ready lists in plain words:

```
   67,789 rows  $   757.89  Industrial machinery manufacturers worldwide  https://specstream.ai/data/manufacturers/industrial-machinery
   17,972 rows  $   259.72  Industrial machinery manufacturers in the United States  https://specstream.ai/data/manufacturers/industrial-machinery/united-states
    5,397 rows  $   133.97  Industrial machinery manufacturers in Germany  https://specstream.ai/data/manufacturers/industrial-machinery/germany
```

## The calls

| Call | Key | Cost |
|---|---|---|
| `GET /v1/data/lists/search?q=<the list>` | none | free |
| `GET /v1/data/lists/sample?page=<list page>` | none | free, the 10 newest rows |
| `GET /v1/data/lists/rows?page=<list page>&max_cents=<most>` | API key | 5 cents a row the first time, free after; `max_cents=0` prices them |

All three answer at `https://api.specstream.ai`. The same lists are on the MCP server as `find_ready_list`.

## What each row carries

| Dataset | Columns |
|---|---|
| Manufacturers | Company, Website, Domain, Phone, City, Region, Country, Vertical, Category, Web authority rank, Confidence, Source, Licence |
| Store locations | Brand, Address, City, Region, Postcode, Country, Latitude, Longitude, Phone, Opening hours, Category, Brand Wikidata ID, Source |
| Investors | Firm, Legal name, Strategy, Private fund types, Private funds, Private fund gross assets, Regulatory AUM, CRD number, SEC number, Website, Latest Form ADV filing, Source |

## Prices

| | Price |
|---|---|
| Newest 100 rows of a list | $15 |
| Newest 1,000 rows of a list over 1,000 rows | $50 |
| Newest 10,000 rows of a list over 10,000 rows | $180 |
| A whole list | 5 cents a row for the first 2,000 rows and 1 cent after, $15 minimum |
| Rows by API | 5 cents a row the first time |
| Free credit when you sign up | $2, no card |
| Monthly plans | Starter $49, Growth $199 and Scale $499, each fee paid back as API credit, with 5,000, 25,000 or 100,000 ready list rows a month; Enterprise from $2,500 a month |

## Free finders and open samples

* Free finders in the browser: [global manufacturer finder](https://specstream.ai/tools/global-manufacturer-finder), [global store locations finder](https://specstream.ai/tools/global-store-locations-finder), [VC investor finder](https://specstream.ai/tools/vc-investor-finder) and the [dataset finder](https://specstream.ai/tools/dataset-finder)
* Open samples with DOIs on Zenodo: [global chain store locations in 11 countries](https://zenodo.org/records/24814024), [private fund managers from SEC Form ADV](https://zenodo.org/records/24814044) and [industrial manufacturers and B2B suppliers in 45 countries](https://zenodo.org/records/24808956)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Technology stack data, compared with BuiltWith: [BuiltWith alternative](https://specstream.ai/alternatives/builtwith)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)

## License

MIT for the code. Each dataset keeps the license its rows name.
