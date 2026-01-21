# QUICK START - PART 4 EXERCISES ⚡

## Flask App Running ✅
**Server**: http://127.0.0.1:5000  
**Status**: Active and ready to test

---

## Quick Test URLs

### Exercise 4.1: Product Page
```
http://127.0.0.1:5000/product/1        → Laptop
http://127.0.0.1:5000/product/2        → Smartphone  
http://127.0.0.1:5000/product/3        → Tablet
http://127.0.0.1:5000/product/999      → 404 Not Found
```

### Exercise 4.2: Category + Product
```
http://127.0.0.1:5000/category/electronics/product/1
http://127.0.0.1:5000/category/gadgets/product/2
http://127.0.0.1:5000/category/computers/product/3
```

### Exercise 4.3: Search
```
http://127.0.0.1:5000/search/laptop
http://127.0.0.1:5000/search/smartphone
http://127.0.0.1:5000/search/python%20flask
```

Or use the **search form** on any page to submit custom queries.

---

## Code Overview

### Routes in app.py

**Exercise 4.1:**
```python
@app.route('/product/<int:product_id>')
def product_page(product_id):
    # Returns product details or 404 error
```

**Exercise 4.2:**
```python
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):
    # Returns both category and product info
```

**Exercise 4.3:**
```python
@app.route('/search/<query>')
def search(query):
    # Returns search results for query

@app.route('/search-redirect')  # BONUS
def search_redirect():
    # Handles search form submission
```

---

## Key Concepts Demonstrated

✅ **URL Parameters**: `<variable>`, `<int:variable>`, `<variable_name>`  
✅ **Multiple Parameters**: `/category/<name>/product/<id>`  
✅ **Error Handling**: 404 errors for invalid products  
✅ **Form Submission**: Search form redirects to dynamic route  
✅ **Template Rendering**: render_template() with multiple variables  

---

## Next Steps

1. **Test all routes** using the URLs above
2. **Try invalid inputs** (e.g., /product/999)
3. **Use the search form** to submit queries
4. **View source** in templates/ folder
5. **Modify data** in the products dictionary

---

## Stop the Server

In the terminal where Flask is running:
```
Press CTRL+C
```

---

## Restart the Server

```powershell
cd c:\Users\Admin\OneDrive\Desktop\assi1\flask-basics\part-4
python app.py
```

---

**All Exercises Complete! ✅**
