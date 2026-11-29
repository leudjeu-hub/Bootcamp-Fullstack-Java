# -*- coding: utf-8 -*-
# English translation of the Python track (same slide order as content_py.py). Code stays identical.
# "REUSE" = lesson taken from the Java track (already translated), adapted with SUBS.
from i18n_helpers import *

PROJECT = """
<p>Throughout the bootcamp you build <b>a single application</b>, end to end:
<b>LibraStock</b>, a stock management app for a bookshop and stationery store.</p>
<ul>
<li><b>Products</b>: books, notebooks, pens… with price, stock quantity and category.</li>
<li><b>Stock movements</b>: incoming (supplier delivery) and outgoing (sale).</li>
<li><b>Alerts</b>: list of products below the minimum threshold.</li>
<li><b>Users</b>: <code>VENDEUR</code> (seller) role and <code>ADMIN</code> role.</li>
</ul>
<p>Each module adds a building block: the PostgreSQL database, then the Python/FastAPI API, then the React interface,
then the automated pipeline. At the end you have a real project to show in your portfolio.</p>
<p><small>It is the same project as in the Java track: only the server side changes, so you can compare both approaches.
The code examples use French names (e.g. <code>produit</code> = product, <code>vendre</code> = sell) so that the code is identical in all three languages.</small></p>
"""

SUBS = [
    ("which calls the <b>Spring Boot</b> API (server), which reads and writes to <b>MySQL</b>",
     "which calls the <b>FastAPI</b> API (server), which reads and writes to <b>PostgreSQL</b>"),
    ("3306 = MySQL, 8080 = usually Spring Boot locally", "5432 = PostgreSQL, 8000 = usually FastAPI locally"),
    ("Running Java code", "Running Python code"),
    ("On the Spring side, allow the front-end origin (CORS): <code>@CrossOrigin(\"http://localhost:5173\")</code> or a global configuration.",
     "On the FastAPI side, allow the front-end origin (CORS) with <code>CORSMiddleware</code>: <code>app.add_middleware(CORSMiddleware, allow_origins=[\"http://localhost:5173\"], allow_methods=[\"*\"], allow_headers=[\"*\"])</code>."),
    ("(MySQL, PostgreSQL…)", "(PostgreSQL, MySQL, SQLite…)"),
]

MODULES = [
M("Weeks 1 & 2", "Computing fundamentals",
  "Understand what happens behind a web application: the server, Git and the Python language.",
  "A public GitHub repository containing a small command-line Python program (managing an in-memory product list), with a virtual environment, a <code>requirements.txt</code> and at least 5 clean commits.",
[
"REUSE",
"REUSE",
L("What is Python?", [
 G(["Understand what an interpreted language is", "Install Python and choose an editor", "Write variables, conditions, loops, lists and functions"]),
 TX("Python in one slide", """
<p><b>Python</b> is an <b>interpreted</b>, <b>dynamically typed</b> language known for its readability. It is widely used for the web (FastAPI, Django), data, AI and automation.</p>
<div class="flow"><span>📄 main.py<br><small>source code</small></span><span class="arrow">python3 →</span><span>🐍 Interpreter<br><small>reads and runs line by line</small></span></div>
<ul>
<li><b>No separate compilation</b>: <code>python3 main.py</code> runs the file directly.</li>
<li><b>Blocks</b> are defined by <b>indentation</b> (4 spaces), not by curly braces.</li>
<li>Install <b>Python 3.12</b> or newer from <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a> (on a Mac, Homebrew also works).</li>
<li>Recommended <b>editor</b>: VS Code + Python extension, or PyCharm Community (free).</li>
</ul>
<p><b>Compared to Java</b>: less code to write and a faster start, but type errors only show up at runtime. <b>Type hints</b> (<code>prix: float</code>) and checking tools partly make up for that, and FastAPI relies on them heavily.</p>
"""),
 CO("Variables and types"),
 CO("Conditions and loops", "Watch the <b>indentation</b>: it defines what is \"inside\" the <code>if</code> or the loop. A forgotten indent = a bug or an <code>IndentationError</code>."),
 CO("Lists and dictionaries"),
 CO("Functions", "Annotations like <code>-> float</code> are not checked by Python at runtime, but your editor and tools such as <b>mypy</b> use them to catch errors."),
 QU("How does Python know which lines belong to an if block?", ["Curly braces { }", "Indentation", "The end keyword", "Semicolons"], "In Python, <b>indentation</b> is part of the syntax. By convention: 4 spaces per level."),
 QU("What data type is {\"nom\": \"Cahier\", \"stock\": 140}?", ["A list", "A tuple", "A dictionary", "A string"], "A <b>dictionary</b> (<code>dict</code>) maps keys to values. It is the structure closest to a JSON object."),
 EX("Exercise: stock functions", """
<ol><li>Create a file <code>stock.py</code> with a list of 5 products (dictionaries with <code>nom</code>, <code>prix</code>, <code>stock</code>, <code>seuil</code>).</li>
<li>Write a function <code>valeur_totale(produits)</code> that returns the total stock value.</li>
<li>Write a function <code>produits_en_alerte(produits)</code> that returns the names of products below their threshold.</li>
<li>Print both results with <code>python3 stock.py</code>.</li></ol>
"""),
]),
L("Python: objects, modules and environments", [
 G(["Create classes and objects", "Handle errors with exceptions", "Isolate a project with a virtual environment (venv) and pip", "Organise code into modules"]),
 TX("Objects in Python", """
<p>A <b>class</b> is a blueprint, an <b>object</b> is an instance built from it.
In LibraStock, <code>Produit</code> (product) is a class; "Cahier A4" is an object.</p>
<ul>
<li><code>__init__</code> is the <b>constructor</b>: it initialises the attributes.</li>
<li><code>self</code> is the current object (like <code>this</code> in Java), always the first parameter of methods.</li>
<li>There is no <code>private</code> in Python: by <b>convention</b>, an attribute starting with <code>_</code> is internal and should not be changed from outside.</li>
</ul>
<p><b>Business rules</b> (never sell more than the stock) go into methods: that is <b>encapsulation</b>.</p>
"""),
 CO("A Produit class"),
 CO("dataclass and Enum: less code", "You'll meet this idea again (classes described by typed fields) with <b>Pydantic</b> and <b>SQLAlchemy</b> in module 3."),
 CO("Virtual environment and pip", "Golden rule: <b>one project = one virtual environment</b>. Never commit <code>.venv/</code>, only <code>requirements.txt</code>."),
 CO("Organising code into modules", "One <code>.py</code> file = one <b>module</b>. A folder with <code>__init__.py</code> = a <b>package</b>."),
 QU("What is a virtual environment (venv) for?", ["Making Python faster", "Isolating a project's dependencies from other projects", "Hosting the project on GitHub", "Compiling the code"], "Each project gets its own libraries and versions, with no conflict with other projects or with the system Python."),
 QU("What does self represent in a method?", ["The class itself", "The object the method is called on", "The current module", "The first argument passed by the user"], "In <code>cahier.vendre(3)</code>, Python calls <code>Produit.vendre(cahier, 3)</code>: <code>self</code> is <code>cahier</code>."),
 EX("🎯 Module 1 deliverable", """
<p>Create a command-line program <b>LibraStock v0</b>:</p>
<ul><li>a <code>Produit</code> class with the sales rules (<code>StockInsuffisant</code> exception = insufficient stock);</li>
<li>a menu: 1. list · 2. add · 3. sell · 4. alerts · 0. quit;</li>
<li>data kept in memory (a list of products);</li>
<li>a virtual environment, a <code>requirements.txt</code> and a <code>.gitignore</code>;</li>
<li>the code on GitHub with at least 5 clear commits and a README.</li></ul>
"""),
]),
]),
M("Weeks 3 & 4", "Databases",
  "Store data durably with SQL and PostgreSQL, then query it from Python.",
  "A <code>schema.sql</code> script and a <code>data.sql</code> script that create and fill the LibraStock database (categories, products, movements), a <code>requetes.sql</code> file with 10 useful queries and a Python script <code>rapport.py</code> that prints the alerts.",
[
"REUSE",
"REUSE",
L("PostgreSQL in practice: joins, aggregates and Python", [
 G(["Install and start PostgreSQL", "Combine tables with JOIN", "Calculate with COUNT, SUM, GROUP BY", "Query the database from Python", "Deliver the module 2 scripts"]),
 CO("Start PostgreSQL (with Docker, recommended)", "Without Docker: install PostgreSQL from postgresql.org (or <b>Postgres.app</b> on a Mac). To explore the database graphically: <b>pgAdmin</b> or <b>DBeaver</b> (both free)."),
 CO("JOIN: combining several tables"),
 CO("Aggregates: counting and summing", "<code>WHERE</code> filters rows <i>before</i> grouping, <code>HAVING</code> filters groups <i>after</i>. With PostgreSQL you repeat the expression in <code>HAVING</code> (the alias is not accepted there)."),
 CO("Querying PostgreSQL from Python", "<b>Never</b> build a query by pasting text in (<code>f\"... WHERE nom = '{nom}'\"</code>): that opens the door to <b>SQL injection</b>. Always pass values as parameters (<code>%s</code>)."),
 QU("Which clause groups rows to calculate a total per category?", ["ORDER BY", "GROUP BY", "LIMIT", "JOIN"], "<code>GROUP BY</code> creates one group per value; <code>SUM</code>, <code>COUNT</code>, <code>AVG</code> calculate on each group."),
 QU("Why pass values with %s instead of inserting them into the SQL text?", ["It's quicker to write", "To prevent SQL injection", "Because PostgreSQL doesn't accept f-strings", "To sort the results"], "The driver sends the query and the values separately: a malicious value cannot change the query."),
 EX("🎯 Module 2 deliverable", """
<p>In your repository, create a <code>database/</code> folder with:</p>
<ul><li><code>schema.sql</code>: the 4 tables (categorie, produit, mouvement_stock, utilisateur);</li>
<li><code>data.sql</code>: at least 3 categories, 15 products and 20 movements;</li>
<li><code>requetes.sql</code>: 10 commented queries (alerts, revenue per month, top 5 sales…);</li>
<li><code>rapport.py</code>: a Python script that prints the products on alert and the stock value per category.</li></ul>
"""),
]),
]),
M("Weeks 5 to 8", "The framework: FastAPI",
  "Build a professional REST API with FastAPI, Pydantic, SQLAlchemy and PostgreSQL, tested and secured.",
  "A working FastAPI API (product CRUD, stock movements, alerts) connected to PostgreSQL, with validation, Alembic migrations, error handling, pytest tests and JWT authentication.",
[
L("Introduction to FastAPI", [
 G(["Understand the role of a web framework", "Know why we choose FastAPI", "Create and run a project", "Use the automatic /docs documentation"]),
 TX("Frameworks: why FastAPI?", """
<p>A <b>web framework</b> handles the "plumbing" (receiving HTTP requests, reading JSON, sending responses) so you only write your application's logic.</p>
<table class="tbl">
<tr><th>Framework</th><th>Strengths</th><th>When to choose it</th></tr>
<tr><td><b>FastAPI</b></td><td>Modern, fast, automatic validation from type hints, generated documentation</td><td>REST API + separate front end (our case)</td></tr>
<tr><td><b>Django</b></td><td>"Batteries included": ORM, admin, authentication, templates</td><td>Full server-rendered site, back office</td></tr>
<tr><td><b>Flask</b></td><td>Minimalist and simple</td><td>Small services, prototypes</td></tr>
</table>
<p>FastAPI builds on two components: <b>Pydantic</b> (data validation) and <b>Starlette</b> (asynchronous web server). The application is run by an <b>ASGI</b> server: <b>Uvicorn</b>.</p>
<p><small>To be honest: Django is also in high demand on the job market. Once you master FastAPI, the concepts (routes, ORM, migrations) transfer easily.</small></p>
"""),
 CO("Creating the project"),
 CO("app/main.py: Hello FastAPI"),
 CO("Running the server", "The <b>/docs</b> page is generated from your code and type hints: you can try every route there directly, without Postman."),
 TX("Dependencies with Depends", """
<p>FastAPI has its own <b>dependency injection</b> system: a function declares what it needs, FastAPI provides it.</p>
<ul>
<li>a <b>database session</b> opened and then closed for each request;</li>
<li>the <b>logged-in user</b>, read from the JWT token;</li>
<li>a <b>role check</b> (only an <code>ADMIN</code> may delete).</li>
</ul>
<pre><code>def lister(db: Session = Depends(get_db)): ...</code></pre>
<p>You'll see all three cases in the next lessons. Bonus: in tests you can <b>replace</b> a dependency (e.g. with a test database) without touching the routes.</p>
"""),
 QU("What is the /docs page of a FastAPI application?", ["A README file", "Interactive documentation generated automatically from the code", "The official Python documentation", "A database debugging tool"], "FastAPI generates an <b>OpenAPI</b> specification from the routes and types, and displays it with Swagger UI."),
 EX("Exercise: your first route", """
<ol><li>Create the project and the file <code>app/main.py</code>.</li>
<li>Add a route <code>GET /api/statut</code> that returns <code>{"statut": "ok", "version": "0.1.0"}</code>.</li>
<li>Add a route <code>GET /api/tva/{prix}</code> that returns the price including VAT (20 % by default), adjustable with a <code>?taux=5.5</code> parameter.</li>
<li>Try both routes in <code>/docs</code>, then commit and push.</li></ol>
"""),
]),
L("Building a REST API with Pydantic", [
 G(["Design REST routes", "Validate data with Pydantic", "Return the right HTTP codes", "Organise routes with APIRouter"]),
 TX("The LibraStock routes", """
<table class="tbl">
<tr><th>Method</th><th>URL</th><th>Action</th><th>Code</th></tr>
<tr><td>GET</td><td>/api/produits</td><td>List</td><td>200</td></tr>
<tr><td>GET</td><td>/api/produits/{id}</td><td>Detail</td><td>200 / 404</td></tr>
<tr><td>POST</td><td>/api/produits</td><td>Create</td><td>201</td></tr>
<tr><td>PUT</td><td>/api/produits/{id}</td><td>Update</td><td>200</td></tr>
<tr><td>DELETE</td><td>/api/produits/{id}</td><td>Delete</td><td>204</td></tr>
<tr><td>GET</td><td>/api/produits/alertes</td><td>Low stock</td><td>200</td></tr>
<tr><td>POST</td><td>/api/stock/sortie</td><td>Sale</td><td>200 / 409</td></tr>
</table>
<p>URLs name <b>resources</b> (plural nouns), the HTTP method states the <b>action</b>. It is exactly the same contract as the Spring API in the Java track: the React front end works with both.</p>
"""),
 CO("app/schemas.py: the JSON data", "If data doesn't match the schema (empty name, negative price…), FastAPI automatically answers <b>422</b> with the error details. You write no validation <code>if</code>s."),
 CO("app/routers/produits.py: a CRUD (in memory to start with)", "Route <b>order</b> matters: <code>/alertes</code> must be declared before <code>/{produit_id}</code>, otherwise FastAPI tries to read \"alertes\" as an id."),
 CO("Wiring the router and testing"),
 QU("Which HTTP code should be returned after a product is successfully created?", ["200 OK", "201 Created", "204 No Content", "302 Found"], "<b>201 Created</b> means a new resource was created. You set it with <code>status_code=201</code>."),
 QU("What happens if the client sends {\"nom\": \"Stylo\", \"prix\": -3}?", ["The product is created with a negative price", "FastAPI returns 422 without running the function", "The server crashes with a 500 error", "The price is replaced by 0"], "Pydantic validates the data <i>before</i> your function is called. <code>Field(gt=0)</code> rejects a negative price → <b>422 Unprocessable Entity</b>."),
 EX("Exercise: updating a product", """
<ol><li>Add the route <code>PUT /api/produits/{produit_id}</code> that replaces an existing product.</li>
<li>It returns 404 if the product doesn't exist.</li>
<li>Try it in <code>/docs</code>: create, update, then read.</li></ol>
"""),
]),
L("SQLAlchemy and PostgreSQL", [
 G(["Understand the role of an ORM", "Configure the PostgreSQL connection", "Describe tables with SQLAlchemy", "Evolve the schema with Alembic"]),
 TX("ORM: Python objects instead of SQL", """
<p>An <b>ORM</b> (<i>Object-Relational Mapping</i>) links <b>Python classes</b> and <b>SQL tables</b>:</p>
<div class="flow"><span>🐍 class Produit</span><span class="arrow">⇄ SQLAlchemy ⇄</span><span>🗄️ table produit</span></div>
<ul>
<li><b>SQLAlchemy</b>: the reference ORM in Python (version 2).</li>
<li><b>psycopg</b>: the driver that talks to PostgreSQL.</li>
<li><b>Alembic</b>: <b>migrations</b>, i.e. the versioned history of schema changes (like Git, but for the database).</li>
</ul>
<p>Don't mix them up: <b>SQLAlchemy models</b> (<code>models.py</code>) describe the tables, <b>Pydantic schemas</b> (<code>schemas.py</code>) describe the JSON exchanged with the client.</p>
"""),
 CO("app/database.py: the connection"),
 CO("app/models.py: the tables", "<code>Mapped[int | None]</code> makes the column optional (NULL allowed). The price is a <code>Decimal</code> in the database (no rounding errors); the Pydantic schema turns it into a JSON number."),
 CO("Routes using the database", "<code>ilike</code> = case-insensitive search. SQLAlchemy generates a parameterised query: no SQL injection possible here."),
 CO("Migrations with Alembic", "Always re-read the generated migration file before applying it: autogenerate doesn't detect everything (a renamed column, for example)."),
 QU("What does db.commit() do?", ["It pushes the code to GitHub", "It commits the transaction: the changes are really saved in the database", "It closes the connection", "It creates the tables"], "Until you call <code>commit()</code>, the changes stay in the transaction and can be undone (<code>rollback()</code>)."),
 QU("What is Alembic for?", ["Validating JSON", "Versioning and applying changes to the database schema", "Serving the application", "Hashing passwords"], "Each migration is a versioned file in Git: the whole team (and the CI) can rebuild exactly the same schema."),
 EX("Exercise: alerts from the database", """
<ol><li>Add the route <code>GET /api/produits/alertes</code> that returns the products whose stock is below the threshold, from lowest to highest.</li>
<li>Watch the order in which routes are declared.</li>
<li>Check the result in <code>/docs</code> with the data from your <code>data.sql</code> script.</li></ol>
"""),
]),
L("Quality: errors, tests and security", [
 G(["Isolate business logic in a service", "Return clean JSON errors", "Write tests with pytest", "Understand JWT authentication and roles", "Deliver the module 3 API"]),
 CO("app/services/stock.py: the business logic"),
 CO("The sale route and the 409 error", "The service doesn't deal with HTTP for the business error: the exception handler chooses the <b>409 Conflict</b> code. The module 4 React front end expects exactly this 409."),
 CO("tests/test_api.py: tests with pytest", "Run the tests with <code>pytest -v</code> (install <code>pytest</code> and <code>httpx</code>). When you add security, set the <code>JWT_SECRET</code> variable and also override the <code>utilisateur_courant</code> dependency in the fixture. To test PostgreSQL-specific queries, use a real PostgreSQL database: that's what the CI will do in week 13."),
 TX("Security: JWT and roles", """
<ol class="steps">
<li>The user sends email + password to <code>POST /api/auth/login</code>.</li>
<li>The server checks the password (stored <b>hashed</b> with Argon2, never in plain text).</li>
<li>It returns a signed <b>JWT token</b> containing the identifier, the role and an expiry date.</li>
<li>The client sends this token with every request: <code>Authorization: Bearer &lt;token&gt;</code>.</li>
<li>A <b>FastAPI dependency</b> checks the token and permissions: a <code>VENDEUR</code> (seller) can sell, only an <code>ADMIN</code> can delete a product.</li>
</ol>
<p>Libraries: <b>PyJWT</b> for tokens, <b>pwdlib</b> (Argon2) for passwords.</p>
"""),
 CO("app/securite.py: tokens and roles"),
 CO("Protecting the routes", "The OAuth2 form expects <code>username</code> and <code>password</code> (form format): that's what enables the <b>Authorize</b> button in <code>/docs</code>. At sign-up: <code>hacheur.hash(mot_de_passe)</code>."),
 QU("How should passwords be stored?", ["In plain text in the database", "Encrypted with a key written in the code", "Hashed with an algorithm like Argon2 or bcrypt", "In the JWT token"], "A hash is irreversible: even if the database leaks, the passwords cannot be read directly."),
 EX("🎯 Module 3 deliverable", """
<p>A FastAPI API <code>librastock-api</code> with:</p>
<ul><li>full CRUD for <b>products</b> and <b>categories</b>;</li>
<li><code>POST /api/stock/entree</code> (incoming) and <code>POST /api/stock/sortie</code> (outgoing), with the movement recorded;</li>
<li><code>GET /api/produits/alertes</code>;</li>
<li>Pydantic validation + clean JSON errors (404, 409, 422);</li>
<li>Alembic migrations;</li>
<li>at least 8 passing pytest tests;</li>
<li>JWT login with VENDEUR / ADMIN roles;</li>
<li>a README explaining how to run the project.</li></ul>
""", """
Self-assessment checklist:
[ ] pytest → all tests pass
[ ] alembic upgrade head builds the database from scratch
[ ] All routes tested in /docs (Authorize button)
[ ] No password or secret in the code (environment variables, .env ignored by Git)
[ ] A VENDEUR gets 403 on DELETE /api/produits/{id}
[ ] Selling more than the stock returns 409 and changes nothing
"""),
]),
]),
M("Weeks 9 to 12", "The front end",
  "Build the LibraStock interface with HTML, CSS and React, connected to your FastAPI API.",
  "A LibraStock React app: login, product list with search, add form, recording a sale and an alerts dashboard, connected to your FastAPI API.",
["REUSE", "REUSE", "REUSE", "REUSE"]),
M("Weeks 13 to 16", "Automation",
  "Automate tests, code quality and deployment with GitHub Actions, then deliver the final project.",
  "A GitHub Actions pipeline that checks (ruff), tests (pytest) and builds the API and the front end on every push, an application deployed online and a polished portfolio repository (README, screenshots, architecture diagram).",
[
"REUSE",
L("A pipeline for Python and React", [
 G(["Check and test the Python API automatically", "Use a PostgreSQL database in CI", "Build the React front end automatically", "Manage secrets"]),
 CO(".github/workflows/ci.yml"),
 CO("api/pyproject.toml: configuring the tools", "<b>Ruff</b> is a very fast linter: it flags unused variables, extra imports and likely bugs. <code>ruff format</code> also formats the code automatically."),
 TX("Secrets", """
<p>A password, a JWT signing key or a deployment token must <b>never</b> be written in the code.</p>
<ol class="steps">
<li>Locally: a <code>.env</code> file (listed in <code>.gitignore</code>) and a committed <code>.env.example</code> without the real values.</li>
<li>On GitHub: <b>Settings → Secrets and variables → Actions → New repository secret</b>.</li>
<li>Use it in a workflow: <code>${{ secrets.JWT_SECRET }}</code>. GitHub masks it in the logs.</li>
</ol>
<p>In the CI above the values are deliberately fake (a throwaway test database). Real secrets are used in the <b>deployment</b> step.</p>
<p>Bonus: enable <b>branch protection on main</b> to block merging until the CI is green.</p>
"""),
 QU("Why does the CI start a PostgreSQL service?", ["To store GitHub's logs", "To run the migrations and tests against the same database as in production", "To host the website", "Because pytest requires it"], "Tests against SQLite are fast, but only a real PostgreSQL database guarantees that the migrations and specific queries work."),
 QU("How do you use a secret named DEPLOY_TOKEN in a workflow?", ["$DEPLOY_TOKEN", "${{ secrets.DEPLOY_TOKEN }}", "{{ DEPLOY_TOKEN }}", "os.environ[\"DEPLOY_TOKEN\"]"], "GitHub Actions expression syntax is <code>${{ ... }}</code>, and secrets live in the <code>secrets</code> context."),
 EX("Exercise: break the CI on purpose", """
<ol><li>Add the <code>ci.yml</code> workflow to your project and push to main: check that everything is green in the <b>Actions</b> tab.</li>
<li>Create a branch, add an unused import and change a test so it fails, then open a <i>pull request</i>.</li>
<li>Look at the red ❌: which step fails first, ruff or pytest? Read the logs.</li>
<li>Fix it (<code>ruff check --fix .</code> helps), push again, see the ✅.</li></ol>
""", """
What to remember:
- Every push to the PR re-runs the CI automatically.
- The "Qualité du code" (code quality) step fails first: the following steps are not run.
- The pytest logs show the test name, the line and the expected / actual value.
- With branch protection, the "Merge" button stays blocked while the CI is red.
"""),
]),
L("Deployment and final project", [
 G(["Containerise the API with Docker", "Run the whole application with Docker Compose", "Deploy online", "Prepare your portfolio and CV", "Deliver the final project"]),
 CO("The API Dockerfile"),
 CO("docker-compose.yml: start everything with one command", "<code>docker compose up -d</code> starts the database and the API (values come from the <code>.env</code> file). The built React front end (<code>npm run build</code>) can be served by <b>Nginx</b> or hosted on a static hosting service."),
 TX("Where to deploy?", """
<table class="tbl">
<tr><th>Part</th><th>Simple options to start with</th></tr>
<tr><td>React front end</td><td>GitHub Pages, Netlify, Vercel</td></tr>
<tr><td>FastAPI API</td><td>Render, Railway, Fly.io (with or without Docker), or a small VPS with Nginx</td></tr>
<tr><td>PostgreSQL</td><td>Neon, Supabase, or the managed database of your API host</td></tr>
</table>
<p>Free tiers change often (sleeping after inactivity, storage limits): check the current terms before choosing.
Remember to set <code>DATABASE_URL</code> and <code>JWT_SECRET</code> in the host's environment variables, and to allow the front-end URL in the CORS configuration.</p>
"""),
 TX("Your portfolio", """
<p>A recruiter spends about one minute on your repository. Make it count:</p>
<ul>
<li><b>README</b>: one sentence explaining the project, a screenshot, the link to the live demo.</li>
<li><b>Architecture diagram</b>: React → FastAPI API → PostgreSQL, with the CI/CD pipeline.</li>
<li><b>Tech stack</b> and <b>how to run the project</b> in 3 commands.</li>
<li>A green <b>CI badge</b> at the top of the README, and the link to the live API's <code>/docs</code> page.</li>
<li>On your CV: "Built a fullstack application (Python 3.12, FastAPI, SQLAlchemy, PostgreSQL, React, Docker, GitHub Actions)" + link.</li>
</ul>
"""),
 QU("Why copy requirements.txt and install the dependencies before copying the rest of the code?", ["To make the image more secure", "To benefit from the Docker cache: dependencies are only reinstalled when requirements.txt changes", "Because Python requires it", "To run the tests"], "Docker caches each step. If only your code changes, the \"pip install\" layer is reused: the build goes from several minutes to a few seconds."),
 EX("🏁 Final project", """
<p>Your <code>librastock</code> repository contains:</p>
<ul><li><code>api/</code> (FastAPI), <code>web/</code> (React), <code>database/</code> (module 2 SQL scripts);</li>
<li><code>docker-compose.yml</code> to run everything locally;</li>
<li>a green CI pipeline (ruff + tests + build) and an online deployment;</li>
<li>a portfolio README with a screenshot, a diagram and a demo link.</li></ul>
<p>Present your project in 3 minutes as in a job interview: the problem, your solution, the stack, one difficulty you faced and how you solved it.</p>
""", """
Final checklist:
[ ] git clone + docker compose up → the application works
[ ] Green CI badge in the README
[ ] Live demo reachable (front end + API /docs)
[ ] No secrets in the Git history
[ ] You can explain each layer: React → REST/JSON → FastAPI → Pydantic → SQLAlchemy → PostgreSQL
[ ] You can explain the pipeline: push → ruff → tests → build → deployment
"""),
]),
]),
]
