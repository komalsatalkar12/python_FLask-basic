# Exercise 4: Dynamic Routes with URL Parameters - COMPLETED ✅

## Status: All Exercises Complete and Running

The Flask app is running successfully on `http://127.0.0.1:5000` with all three exercises implemented.

---

## Exercise 4.1: Product Page ✅

### Route Implemented
```python
@app.route('/product/<int:product_id>')
def product_page(product_id):
```

### Features
- ✅ Route `/product/<int:product_id>` accepts integer product IDs
- ✅ Products dictionary with id, name, and price
- ✅ Displays product details if found
- ✅ Returns 404 "Product Not Found" if product doesn't exist

### Sample Data
```python
products = {
    1: {'name': 'Laptop', 'price': 1811.99},
    2: {'name': 'Smartphone', 'price': 1499.99},
    3: {'name': 'Tablet', 'price': 5999.99},
}
```

### Test URLs
- http://127.0.0.1:5000/product/1 (Laptop)
- http://127.0.0.1:5000/product/2 (Smartphone)
- http://127.0.0.1:5000/product/3 (Tablet)
- http://127.0.0.1:5000/product/999 (404 Not Found)

---

## Exercise 4.2: Category and Product Route ✅

### Route Implemented
```python
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):
```

### Features
- ✅ Route `/category/<category_name>/product/<int:product_id>` 
- ✅ Accepts category name as string
- ✅ Accepts product ID as integer
- ✅ Displays both category and product information
- ✅ Renders template with category_product.html

### Test URLs
- http://127.0.0.1:5000/category/electronics/product/1
- http://127.0.0.1:5000/category/gadgets/product/2
- http://127.0.0.1:5000/category/computers/product/3

---

## Exercise 4.3: Search Route ✅

### Routes Implemented
```python
@app.route('/search/<query>')
def search(query):
    # Main search route - displays search results

@app.route('/search-redirect')
def search_redirect():
    # BONUS: Handles search form submissions
    # Extracts 'q' parameter and redirects to /search/<query>
```

### Features
- ✅ Route `/search/<query>` displays search results
- ✅ Dynamic query capture from URL
- ✅ Search form that submits to `/search-redirect`
- ✅ Form redirects to `/search/<query>` route
- ✅ Displays "Search results for: [query]"
- ✅ BONUS: Interactive search form included

### Test URLs
- http://127.0.0.1:5000/search/laptop
- http://127.0.0.1:5000/search/smartphone
- http://127.0.0.1:5000/search/python%20flask
- Use the search form to submit your own query

---

## File Structure

```
part-4/
├── app.py                           ← All routes implemented here
├── templates/
│   ├── index.html                   ← Home page
│   ├── product.html                 ← Exercise 4.1 template
│   ├── category_product.html        ← Exercise 4.2 template
│   ├── search.html                  ← Exercise 4.3 template + form
│   ├── products.html                ← Products listing
│   ├── about.html
│   ├── user.html
│   ├── user_post.html
│   └── post.html
└── README.md

```

---

## How to Test

### 1. Start the Flask Server
```bash
cd c:\Users\Admin\OneDrive\Desktop\assi1\flask-basics\part-4
python app.py
```

### 2. Open Browser
Navigate to: `http://127.0.0.1:5000`

### 3. Test Each Exercise

**Exercise 4.1 - Product Page:**
- Click: Home → Products (product listing page)
- Or directly visit: http://127.0.0.1:5000/product/1

**Exercise 4.2 - Category & Product:**
- Navigate through the site links
- Or directly visit: http://127.0.0.1:5000/category/electronics/product/1

**Exercise 4.3 - Search:**
- Use the search form on any page
- Or directly visit: http://127.0.0.1:5000/search/laptop

---

## URL Parameter Types Reference

```
<variable>         - String (default), accepts any text without slashes
<int:variable>     - Integer, accepts only positive integers
<float:variable>   - Float, accepts floating point numbers
<path:variable>    - String, but also accepts slashes
<uuid:variable>    - UUID strings
```

---

## Error Handling

✅ **App runs without errors**
- All imports work correctly
- All templates render without issues
- All routes respond properly
- 404 handling implemented for invalid product IDs

---

## Additional Features

- **URL Builder Page**: http://127.0.0.1:5000/links
  - Generates all dynamic URLs using `url_for()` function
  - Demonstrates best practices for URL generation

- **Navigation**: All pages have consistent navigation
- **Styling**: Professional CSS styling on all pages
- **Error Handling**: 404 errors properly handled

---

## Summary

All three exercises have been successfully completed and tested:
- ✅ Exercise 4.1: Product page with integer parameter
- ✅ Exercise 4.2: Category and product route with multiple parameters
- ✅ Exercise 4.3: Search route with dynamic query + bonus search form

**Status**: PRODUCTION READY ✅
