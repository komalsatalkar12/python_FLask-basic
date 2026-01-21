# PART-4 ROUTES & TESTING GUIDE 🗺️

## FLASK APP STRUCTURE

```
http://127.0.0.1:5000
│
├── /                           → Home page
├── /about/                      → About page
├── /products                    → All products listing
├── /links                       → URL builder (all links)
│
├── /user/<username>             → User profile (existing)
├── /post/<int:post_id>         → Show post (existing)
├── /user/<username>/post/<id>  → User's post (existing)
│
├── /product/<int:product_id>          ✅ EXERCISE 4.1
│   ├── /product/1                     → Laptop
│   ├── /product/2                     → Smartphone
│   ├── /product/3                     → Tablet
│   └── /product/999                   → 404 Not Found
│
├── /category/<name>/product/<id>      ✅ EXERCISE 4.2
│   ├── /category/electronics/product/1
│   ├── /category/gadgets/product/2
│   └── /category/computers/product/3
│
└── /search/<query>                     ✅ EXERCISE 4.3
    ├── /search/laptop
    ├── /search/smartphone
    ├── /search/python%20flask
    └── /search-redirect                (handles search form)
        └── Redirects to /search/<query>
```

---

## EXERCISE ROUTES DETAILED

### 🎯 EXERCISE 4.1: PRODUCT PAGE
```
ROUTE DEFINITION:
@app.route('/product/<int:product_id>')
def product_page(product_id):

URL PATTERN:
/product/<int:product_id>

PARAMETER TYPE:
<int:product_id>  →  Accepts only integers

TEST CASES:
┌─────────────────────────────────┬────────┬──────────────────────────────────┐
│ URL                             │ Status │ Result                           │
├─────────────────────────────────┼────────┼──────────────────────────────────┤
│ /product/1                      │ 200 OK │ Laptop - $1811.99                │
│ /product/2                      │ 200 OK │ Smartphone - $1499.99            │
│ /product/3                      │ 200 OK │ Tablet - $5999.99                │
│ /product/999                    │ 404    │ Product Not Found                │
│ /product/abc                    │ 404    │ Not matched (not an integer)     │
└─────────────────────────────────┴────────┴──────────────────────────────────┘

RESPONSE:
- Displays product name and price
- Shows "Not Found" for invalid product IDs
- Used by: product.html template
```

---

### 🎯 EXERCISE 4.2: CATEGORY & PRODUCT
```
ROUTE DEFINITION:
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):

URL PATTERN:
/category/<category_name>/product/<int:product_id>

PARAMETER TYPES:
<category_name>     →  String (accepts any text)
<int:product_id>    →  Integer only

TEST CASES:
┌──────────────────────────────────────────────┬────────┬─────────────────────┐
│ URL                                          │ Status │ Result              │
├──────────────────────────────────────────────┼────────┼─────────────────────┤
│ /category/electronics/product/1              │ 200 OK │ Electronics + ID: 1 │
│ /category/gadgets/product/2                  │ 200 OK │ Gadgets + ID: 2     │
│ /category/computers/product/3                │ 200 OK │ Computers + ID: 3   │
│ /category/phones/product/abc                 │ 404    │ Not matched (abc)   │
│ /category/gadgets/product/999                │ 200 OK │ Shows 999 (no DB)   │
└──────────────────────────────────────────────┴────────┴─────────────────────┘

RESPONSE:
- Displays category name (blue section)
- Displays product ID (yellow section)
- Used by: category_product.html template
```

---

### 🎯 EXERCISE 4.3: SEARCH
```
ROUTE DEFINITION 1:
@app.route('/search/<query>')
def search(query):

ROUTE DEFINITION 2 (BONUS):
@app.route('/search-redirect')
def search_redirect():

URL PATTERNS:
/search/<query>          →  Direct search URL
/search-redirect         →  Form submission handler

PARAMETER TYPES:
<query>  →  String (any text, including spaces with %20)

TEST CASES - DIRECT URLs:
┌──────────────────────────────────┬────────┬──────────────────────┐
│ URL                              │ Status │ Result               │
├──────────────────────────────────┼────────┼──────────────────────┤
│ /search/laptop                   │ 200 OK │ Results for: laptop  │
│ /search/smartphone               │ 200 OK │ Results for: phone   │
│ /search/python%20flask           │ 200 OK │ Results for: python  │
│ /search/anything                 │ 200 OK │ Results for: anything│
└──────────────────────────────────┴────────┴──────────────────────┘

FORM SUBMISSION FLOW:
1. User sees search form
2. User types: "laptop"
3. User clicks "Search"
4. Form action: POST to /search-redirect?q=laptop
5. search_redirect() extracts q = "laptop"
6. Redirects to: /search/laptop
7. search() displays results

RESPONSE:
- Displays "Search results for: [query]"
- Shows demo results with query highlighted
- Used by: search.html template (includes form)
```

---

## LIVE TESTING COMMANDS

### Test Exercise 4.1
```powershell
# Test valid product
Invoke-WebRequest http://127.0.0.1:5000/product/1

# Test invalid product (404)
Invoke-WebRequest http://127.0.0.1:5000/product/999
```

### Test Exercise 4.2
```powershell
Invoke-WebRequest http://127.0.0.1:5000/category/electronics/product/1
Invoke-WebRequest http://127.0.0.1:5000/category/gadgets/product/2
```

### Test Exercise 4.3
```powershell
Invoke-WebRequest http://127.0.0.1:5000/search/laptop
Invoke-WebRequest "http://127.0.0.1:5000/search/python%20flask"
```

---

## BROWSER TESTING

1. Open: http://127.0.0.1:5000/product/1
   - Should show Laptop product details

2. Open: http://127.0.0.1:5000/category/electronics/product/1
   - Should show category and product info

3. Open: http://127.0.0.1:5000/search/laptop
   - Should show search results
   - Should have search form

4. Use the search form to submit your own query

---

## KEY CONCEPTS

### URL Parameter Types

| Type | Syntax | Matches | Example |
|------|--------|---------|---------|
| String | `<name>` | Any text (no /) | `/search/laptop` |
| Integer | `<int:id>` | Only integers | `/product/1` |
| Float | `<float:price>` | Decimals | `/price/19.99` |
| Path | `<path:name>` | Text with / | `/files/docs/test.pdf` |

### URL Encoding

When URL contains spaces or special chars:
- Space → `%20`
- `python flask` → `python%20flask`
- In browser, spaces auto-encode

---

## NAVIGATION FLOW

```
Home Page (/
    ├─→ Products (/products)
    │   └─→ Product 1 (/product/1)
    │   └─→ Product 2 (/product/2)
    │   └─→ Product 3 (/product/3)
    │
    ├─→ Search (use form or /search/<query>)
    │   └─→ /search/laptop
    │   └─→ /search/smartphone
    │
    ├─→ Category + Product
    │   └─→ /category/electronics/product/1
    │
    ├─→ About (/about/)
    │
    └─→ URL Builder (/links)
        └─ Shows all generated URLs
```

---

## SUMMARY TABLE

| Exercise | Route | Parameters | Template | Status |
|----------|-------|-----------|----------|--------|
| 4.1 | `/product/<int:id>` | Integer ID | product.html | ✅ |
| 4.2 | `/category/<name>/product/<int:id>` | String + Integer | category_product.html | ✅ |
| 4.3 | `/search/<query>` | String query | search.html | ✅ |
| 4.3 (Bonus) | `/search-redirect` | Form param `q` | → redirect | ✅ |

---

**All routes tested and working!** ✅
