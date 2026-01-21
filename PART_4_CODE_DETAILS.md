# PART-4 CODE IMPLEMENTATION DETAILS 💻

## COMPLETE CODE WALKTHROUGH

### File: part-4/app.py

```python
from flask import Flask, abort, render_template, url_for, request, redirect

app = Flask(__name__)

# =============================================================================
# EXERCISE 4.1: Product page
# =============================================================================
@app.route('/product/<int:product_id>')
def product_page(product_id):
    """
    EXPLANATION:
    - Route accepts INTEGER parameter: <int:product_id>
    - Creates a products dictionary with sample data
    - Gets the product if it exists, else returns 404
    - Passes both product_id and product data to template
    
    PARAMETER VALIDATION:
    - /product/1     ✅ Works (integer)
    - /product/abc   ❌ 404 (not an integer)
    - /product/1.5   ❌ 404 (float, not int)
    """
    products = {
        1: {'name': 'Laptop', 'price': 1811.99},
        2: {'name': 'Smartphone', 'price': 1499.99},
        3: {'name': 'Tablet', 'price': 5999.99},
    }
    product = products.get(product_id)  # Get product or None
    
    if product:
        # Product found, render with data
        return render_template('product.html', 
                             product_id=product_id, 
                             product=product)
    else:
        # Product not found, return 404
        abort(404, description="Product Not Found")


# =============================================================================
# EXERCISE 4.2: Category and product route
# =============================================================================
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):
    """
    EXPLANATION:
    - Route has TWO dynamic segments separated by /
    - <category_name>: String parameter (any text)
    - <int:product_id>: Integer parameter (numbers only)
    - Both parameters extracted and passed to template
    
    PARAMETER VALIDATION:
    - /category/electronics/product/1     ✅ Works
    - /category/gadgets/product/2         ✅ Works
    - /category/phones/product/abc        ❌ 404 (abc not integer)
    - /category/my%20category/product/1   ✅ Works (spaces OK)
    """
    return render_template(
        'category_product.html',
        category=category_name,
        product_id=product_id
    )


# =============================================================================
# EXERCISE 4.3: Search route
# =============================================================================
@app.route('/search/<query>')
def search(query):
    """
    EXPLANATION:
    - Route accepts STRING parameter: <query>
    - Any text accepted (including spaces as %20)
    - Passes query string to template for display
    
    PARAMETER VALIDATION:
    - /search/laptop          ✅ Works
    - /search/python%20flask  ✅ Works (space encoded as %20)
    - /search/anything        ✅ Works (any text)
    """
    return render_template('search.html', query=query)


# BONUS: Search form handler
@app.route('/search-redirect')
def search_redirect():
    """
    BONUS for Exercise 4.3
    
    EXPLANATION:
    - Handles form submissions from search form
    - Gets 'q' parameter from query string (?q=laptop)
    - Redirects to /search/<query> route
    - If no query, redirects to home
    
    FORM FLOW:
    1. User fills search form: <input name="q">
    2. Form submits to /search-redirect?q=laptop
    3. This function receives q parameter
    4. Redirects to /search/laptop
    5. search() function displays results
    
    URL EXAMPLE:
    - User submits: "laptop"
    - Form sends: /search-redirect?q=laptop
    - We redirect to: /search/laptop
    """
    query = request.args.get('q', '')  # Get 'q' from ?q=value
    if query:
        # Redirect to search results page
        return redirect(url_for('search', query=query))
    else:
        # No query, go back to home
        return redirect(url_for('home'))
```

---

## TEMPLATE FILES

### File: part-4/templates/product.html

Key sections:
```html
<!-- Display product name -->
<h1>{{ product.name }}</h1>

<!-- Display product price -->
<div class="price">$ {{ product.price }}</div>

<!-- Product ID reference -->
<p>Product ID: {{ product_id }}</p>
```

Variables received from Flask:
- `product_id` - The ID from URL (e.g., 1)
- `product` - Dictionary with name and price

---

### File: part-4/templates/category_product.html

Key sections:
```html
<!-- Display category -->
<div class="category-section">
    <h2>Category: {{ category }}</h2>
</div>

<!-- Display product ID -->
<div class="product-section">
    <p>Product ID: {{ product_id }}</p>
</div>
```

Variables received from Flask:
- `category` - The category name from URL (e.g., "electronics")
- `product_id` - The product ID from URL (e.g., 1)

---

### File: part-4/templates/search.html

Key sections:
```html
<!-- Display search query -->
<h1>Search Results for:</h1>
<div class="search-query">{{ query }}</div>

<!-- Search form (BONUS) -->
<form action="/search-redirect" method="get">
    <input type="text" name="q" placeholder="Enter search...">
    <button type="submit">Search</button>
</form>

<!-- Display results with query -->
<p>Results for: <strong>{{ query }}</strong></p>
```

Variables received from Flask:
- `query` - The search query from URL (e.g., "laptop")

---

## KEY FLASK CONCEPTS USED

### 1. URL Parameters

**Syntax**: `<variable_name>` or `<type:variable_name>`

```python
# String parameter (default)
@app.route('/search/<query>')

# Integer parameter
@app.route('/product/<int:product_id>')

# Multiple parameters
@app.route('/category/<category_name>/product/<int:product_id>')
```

### 2. Parameter Types

```python
# <variable>           - String (any text except /)
@app.route('/user/<username>')      # /user/alice ✅, /user/alice/bob ❌

# <int:variable>       - Integer only
@app.route('/product/<int:id>')     # /product/1 ✅, /product/abc ❌

# <float:variable>     - Decimal numbers
@app.route('/price/<float:amount>')  # /price/19.99 ✅

# <path:variable>      - String with slashes
@app.route('/files/<path:filename>') # /files/docs/test.pdf ✅

# <uuid:variable>      - UUID format
@app.route('/item/<uuid:id>')        # /item/12345-abcde ✅
```

### 3. Template Variables

**In Python (app.py)**:
```python
return render_template('product.html', 
                      product_id=1,
                      product={'name': 'Laptop', 'price': 999})
```

**In HTML (product.html)**:
```html
{{ product_id }}           <!-- Displays: 1 -->
{{ product.name }}         <!-- Displays: Laptop -->
{{ product.price }}        <!-- Displays: 999 -->
```

### 4. Error Handling

```python
# Method 1: Using abort()
if not product:
    abort(404, description="Product Not Found")

# Method 2: Flask automatically aborts if parameter type doesn't match
@app.route('/product/<int:id>')
# /product/abc automatically returns 404 (not an integer)
```

### 5. Redirects (for bonus search form)

```python
# Import at top
from flask import redirect, url_for

# Redirect to another route
return redirect(url_for('search', query='laptop'))

# This generates URL like: /search/laptop
# Then sends browser there
```

### 6. Request Parameters

```python
# Get value from URL query string (?q=value)
query = request.args.get('q', '')  # Default to '' if not provided

# URL: /search-redirect?q=laptop
# Result: query = 'laptop'
```

---

## REQUEST FLOW EXAMPLES

### Example 1: Exercise 4.1 (Product Page)

```
1. USER ACTION
   Browser: http://127.0.0.1:5000/product/2

2. FLASK ROUTING
   Route matches: @app.route('/product/<int:product_id>')
   Extracts: product_id = 2 (as integer)

3. FUNCTION EXECUTION
   product_page(product_id=2) called
   products[2] = {'name': 'Smartphone', 'price': 1499.99}
   Returns: render_template('product.html', product_id=2, product=...)

4. TEMPLATE RENDERING
   {{ product.name }}      → Smartphone
   {{ product.price }}     → 1499.99
   {{ product_id }}        → 2

5. RESPONSE
   HTML page with Smartphone details
```

### Example 2: Exercise 4.3 (Search Form)

```
1. USER ACTION
   Types: "python flask"
   Clicks: Search button

2. FORM SUBMISSION
   Form action: /search-redirect
   Method: GET
   Data: ?q=python+flask (or ?q=python%20flask)

3. FLASK ROUTING
   Route matches: @app.route('/search-redirect')
   Extracts: q = 'python flask' (from query string)

4. FUNCTION EXECUTION
   search_redirect() called
   query = request.args.get('q', '')  # Gets 'python flask'
   Returns: redirect(url_for('search', query='python flask'))

5. REDIRECT
   Browser: /search/python%20flask

6. FLASK ROUTING (AGAIN)
   Route matches: @app.route('/search/<query>')
   Extracts: query = 'python flask'

7. FUNCTION EXECUTION
   search(query='python flask') called
   Returns: render_template('search.html', query='python flask')

8. TEMPLATE RENDERING
   {{ query }}  → python flask
   Search results displayed

9. RESPONSE
   HTML page with search results
```

---

## DEBUGGING TIPS

### Check URL Format
```python
# Valid
/product/1
/product/123

# Invalid (get 404)
/product/abc      # Not an integer
/product/1.5      # Float, not integer
/product/         # Missing parameter
```

### Check Parameter Names Match
```python
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):  # Names must match!
    # ✅ Correct: parameter names match route

@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(cat, prod):  # ❌ Wrong: names don't match
    # This will cause an error!
```

### Check Template Variables
```python
# Passed to template
return render_template('search.html', query=query)

# Used in template
{{ query }}        <!-- ✅ Correct -->
{{ search_query }} <!-- ❌ Wrong (variable not defined) -->
```

---

## SUMMARY

| Feature | Exercise | Example | Status |
|---------|----------|---------|--------|
| String parameter | 4.3 | `/search/<query>` | ✅ |
| Integer parameter | 4.1 | `/product/<int:id>` | ✅ |
| Multiple parameters | 4.2 | `/category/<name>/product/<int:id>` | ✅ |
| Error handling | 4.1 | `abort(404)` | ✅ |
| Form submission | 4.3 | Form → /search-redirect → redirect | ✅ |

**All implementations complete and tested!** ✅
