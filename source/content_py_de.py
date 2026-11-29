# -*- coding: utf-8 -*-
# Deutsche Übersetzung des Python-Kurses (gleiche Folienreihenfolge wie content_py.py). Der Code bleibt identisch.
# "REUSE" = Lektion aus dem Java-Kurs (bereits übersetzt), angepasst über SUBS.
from i18n_helpers import *

PROJECT = """
<p>Während des gesamten Bootcamps baust du <b>eine einzige Anwendung</b> von Anfang bis Ende:
<b>LibraStock</b>, eine Lagerverwaltung für eine Buch- und Schreibwarenhandlung.</p>
<ul>
<li><b>Produkte</b>: Bücher, Hefte, Stifte … mit Preis, Lagerbestand und Kategorie.</li>
<li><b>Lagerbewegungen</b>: Eingänge (Lieferung) und Ausgänge (Verkauf).</li>
<li><b>Warnungen</b>: Liste der Produkte unter dem Mindestbestand.</li>
<li><b>Benutzer</b>: Rolle <code>VENDEUR</code> (Verkäufer) und Rolle <code>ADMIN</code>.</li>
</ul>
<p>Jedes Modul fügt einen Baustein hinzu: die PostgreSQL-Datenbank, dann die Python/FastAPI-API, dann die React-Oberfläche,
dann die automatische Pipeline. Am Ende hast du ein echtes Projekt für dein Portfolio.</p>
<p><small>Es ist dasselbe Projekt wie im Java-Kurs: Nur die Serverseite ändert sich, so kannst du beide Ansätze vergleichen.
Die Codebeispiele verwenden französische Namen (z. B. <code>produit</code> = Produkt, <code>vendre</code> = verkaufen), damit der Code in allen drei Sprachen identisch ist.</small></p>
"""

SUBS = [
    ("die die <b>Spring-Boot</b>-API (Server) aufruft, die in <b>MySQL</b> (Datenbankserver) liest und schreibt",
     "die die <b>FastAPI</b>-API (Server) aufruft, die in <b>PostgreSQL</b> (Datenbankserver) liest und schreibt"),
    ("3306 = MySQL, 8080 = lokal meist Spring Boot", "5432 = PostgreSQL, 8000 = lokal meist FastAPI"),
    ("Java-Code ausführen", "Python-Code ausführen"),
    ("Erlaube auf der Spring-Seite die Herkunft des Frontends (CORS): <code>@CrossOrigin(\"http://localhost:5173\")</code> oder eine globale Konfiguration.",
     "Erlaube auf der FastAPI-Seite die Herkunft des Frontends (CORS) mit <code>CORSMiddleware</code>: <code>app.add_middleware(CORSMiddleware, allow_origins=[\"http://localhost:5173\"], allow_methods=[\"*\"], allow_headers=[\"*\"])</code>."),
    ("(MySQL, PostgreSQL …)", "(PostgreSQL, MySQL, SQLite …)"),
]

MODULES = [
M("Woche 1 & 2", "Grundlagen der Informatik",
  "Verstehen, was hinter einer Webanwendung passiert: der Server, Git und die Programmiersprache Python.",
  "Ein öffentliches GitHub-Repository mit einem kleinen Python-Kommandozeilenprogramm (Produktliste im Arbeitsspeicher), mit virtueller Umgebung, einer <code>requirements.txt</code> und mindestens 5 sauberen Commits.",
[
"REUSE",
"REUSE",
L("Was ist Python?", [
 G(["Verstehen, was eine interpretierte Sprache ist", "Python installieren und einen Editor wählen", "Variablen, Bedingungen, Schleifen, Listen und Funktionen schreiben"]),
 TX("Python auf einer Folie", """
<p><b>Python</b> ist eine <b>interpretierte</b>, <b>dynamisch typisierte</b> Sprache, bekannt für ihre gute Lesbarkeit. Sie wird viel im Web (FastAPI, Django), in Data, KI und Automatisierung eingesetzt.</p>
<div class="flow"><span>📄 main.py<br><small>Quellcode</small></span><span class="arrow">python3 →</span><span>🐍 Interpreter<br><small>liest und führt Zeile für Zeile aus</small></span></div>
<ul>
<li><b>Keine separate Kompilierung</b>: <code>python3 main.py</code> führt die Datei direkt aus.</li>
<li><b>Blöcke</b> werden durch <b>Einrückung</b> (4 Leerzeichen) festgelegt, nicht durch geschweifte Klammern.</li>
<li>Installiere <b>Python 3.12</b> oder neuer von <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a> (auf dem Mac geht auch Homebrew).</li>
<li>Empfohlener <b>Editor</b>: VS Code + Python-Erweiterung oder PyCharm Community (kostenlos).</li>
</ul>
<p><b>Im Vergleich zu Java</b>: weniger Code und ein schnellerer Einstieg, aber Typfehler zeigen sich erst zur Laufzeit. <b>Typannotationen</b> (<code>prix: float</code>) und Prüfwerkzeuge gleichen das teilweise aus – FastAPI nutzt sie intensiv.</p>
"""),
 CO("Variablen und Datentypen"),
 CO("Bedingungen und Schleifen", "Achte auf die <b>Einrückung</b>: Sie legt fest, was „im“ <code>if</code> oder in der Schleife steht. Eine vergessene Einrückung = ein Bug oder ein <code>IndentationError</code>."),
 CO("Listen und Dictionaries"),
 CO("Funktionen", "Annotationen wie <code>-> float</code> prüft Python zur Laufzeit nicht, aber dein Editor und Werkzeuge wie <b>mypy</b> nutzen sie, um Fehler zu finden."),
 QU("Woran erkennt Python, welche Zeilen zu einem if-Block gehören?", ["An geschweiften Klammern { }", "An der Einrückung", "Am Schlüsselwort end", "An Semikolons"], "In Python ist die <b>Einrückung</b> Teil der Syntax. Konvention: 4 Leerzeichen pro Ebene."),
 QU("Welcher Datentyp ist {\"nom\": \"Cahier\", \"stock\": 140}?", ["Eine Liste", "Ein Tupel", "Ein Dictionary", "Ein String"], "Ein <b>Dictionary</b> (<code>dict</code>) ordnet Schlüsseln Werte zu. Es ist die Struktur, die einem JSON-Objekt am nächsten kommt."),
 EX("Übung: Lagerfunktionen", """
<ol><li>Erstelle eine Datei <code>stock.py</code> mit einer Liste von 5 Produkten (Dictionaries mit <code>nom</code>, <code>prix</code>, <code>stock</code>, <code>seuil</code>).</li>
<li>Schreibe eine Funktion <code>valeur_totale(produits)</code>, die den Gesamtwert des Lagers zurückgibt.</li>
<li>Schreibe eine Funktion <code>produits_en_alerte(produits)</code>, die die Namen der Produkte unter der Schwelle zurückgibt.</li>
<li>Gib beide Ergebnisse mit <code>python3 stock.py</code> aus.</li></ol>
"""),
]),
L("Python: Objekte, Module und Umgebungen", [
 G(["Klassen und Objekte erstellen", "Fehler mit Exceptions behandeln", "Ein Projekt mit einer virtuellen Umgebung (venv) und pip isolieren", "Code in Module aufteilen"]),
 TX("Objekte in Python", """
<p>Eine <b>Klasse</b> ist ein Bauplan, ein <b>Objekt</b> ist eine daraus erzeugte Instanz.
In LibraStock ist <code>Produit</code> (Produkt) eine Klasse; „Cahier A4“ ist ein Objekt.</p>
<ul>
<li><code>__init__</code> ist der <b>Konstruktor</b>: Er initialisiert die Attribute.</li>
<li><code>self</code> ist das aktuelle Objekt (wie <code>this</code> in Java), immer der erste Parameter einer Methode.</li>
<li>In Python gibt es kein <code>private</code>: Per <b>Konvention</b> ist ein Attribut mit <code>_</code> am Anfang intern und sollte von außen nicht geändert werden.</li>
</ul>
<p><b>Geschäftsregeln</b> (nie mehr verkaufen als vorhanden) gehören in die Methoden: Das ist <b>Kapselung</b>.</p>
"""),
 CO("Eine Klasse Produit"),
 CO("dataclass und Enum: weniger Code", "Diese Idee (Klassen, die durch typisierte Felder beschrieben werden) findest du in Modul 3 bei <b>Pydantic</b> und <b>SQLAlchemy</b> wieder."),
 CO("Virtuelle Umgebung und pip", "Goldene Regel: <b>ein Projekt = eine virtuelle Umgebung</b>. <code>.venv/</code> wird nie versioniert, nur die <code>requirements.txt</code>."),
 CO("Code in Module aufteilen", "Eine <code>.py</code>-Datei = ein <b>Modul</b>. Ein Ordner mit <code>__init__.py</code> = ein <b>Package</b>."),
 QU("Wofür ist eine virtuelle Umgebung (venv) da?", ["Um Python schneller zu machen", "Um die Abhängigkeiten eines Projekts von anderen Projekten zu isolieren", "Um das Projekt auf GitHub zu hosten", "Um den Code zu kompilieren"], "Jedes Projekt hat seine eigenen Bibliotheken und Versionen – ohne Konflikte mit anderen Projekten oder dem System-Python."),
 QU("Was steht self in einer Methode?", ["Die Klasse selbst", "Das Objekt, auf dem die Methode aufgerufen wird", "Das aktuelle Modul", "Das erste Argument, das der Benutzer übergibt"], "Bei <code>cahier.vendre(3)</code> ruft Python <code>Produit.vendre(cahier, 3)</code> auf: <code>self</code> ist <code>cahier</code>."),
 EX("🎯 Ergebnis Modul 1", """
<p>Erstelle ein Kommandozeilenprogramm <b>LibraStock v0</b>:</p>
<ul><li>eine Klasse <code>Produit</code> mit den Verkaufsregeln (Exception <code>StockInsuffisant</code> = Bestand nicht ausreichend);</li>
<li>ein Menü: 1. auflisten · 2. hinzufügen · 3. verkaufen · 4. Warnungen · 0. beenden;</li>
<li>die Daten im Arbeitsspeicher (eine Liste von Produkten);</li>
<li>eine virtuelle Umgebung, eine <code>requirements.txt</code> und eine <code>.gitignore</code>;</li>
<li>den Code auf GitHub mit mindestens 5 klaren Commits und einer README.</li></ul>
"""),
]),
]),
M("Woche 3 & 4", "Datenbanken",
  "Daten dauerhaft speichern mit SQL und PostgreSQL und sie aus Python heraus abfragen.",
  "Ein Skript <code>schema.sql</code> und ein Skript <code>data.sql</code>, die die LibraStock-Datenbank anlegen und befüllen (Kategorien, Produkte, Bewegungen), eine Datei <code>requetes.sql</code> mit 10 nützlichen Abfragen und ein Python-Skript <code>rapport.py</code>, das die Warnungen ausgibt.",
[
"REUSE",
"REUSE",
L("PostgreSQL in der Praxis: Joins, Aggregate und Python", [
 G(["PostgreSQL installieren und starten", "Tabellen mit JOIN verknüpfen", "Mit COUNT, SUM, GROUP BY rechnen", "Die Datenbank aus Python abfragen", "Die Skripte von Modul 2 abgeben"]),
 CO("PostgreSQL starten (mit Docker, empfohlen)", "Ohne Docker: Installiere PostgreSQL von postgresql.org (oder <b>Postgres.app</b> auf dem Mac). Zum grafischen Erkunden der Datenbank: <b>pgAdmin</b> oder <b>DBeaver</b> (beide kostenlos)."),
 CO("JOIN: mehrere Tabellen verknüpfen"),
 CO("Aggregate: zählen und summieren", "<code>WHERE</code> filtert Zeilen <i>vor</i> der Gruppierung, <code>HAVING</code> filtert Gruppen <i>danach</i>. In PostgreSQL wiederholt man den Ausdruck in <code>HAVING</code> (der Alias ist dort nicht erlaubt)."),
 CO("PostgreSQL aus Python abfragen", "Baue eine Abfrage <b>nie</b> durch Einfügen von Text zusammen (<code>f\"... WHERE nom = '{nom}'\"</code>): Das öffnet die Tür für <b>SQL-Injection</b>. Übergib Werte immer als Parameter (<code>%s</code>)."),
 QU("Welche Klausel gruppiert Zeilen, um eine Summe pro Kategorie zu berechnen?", ["ORDER BY", "GROUP BY", "LIMIT", "JOIN"], "<code>GROUP BY</code> bildet eine Gruppe pro Wert; <code>SUM</code>, <code>COUNT</code>, <code>AVG</code> rechnen auf jeder Gruppe."),
 QU("Warum übergibt man Werte mit %s, statt sie in den SQL-Text einzufügen?", ["Es ist schneller zu schreiben", "Um SQL-Injection zu verhindern", "Weil PostgreSQL keine f-Strings akzeptiert", "Um die Ergebnisse zu sortieren"], "Der Treiber sendet Abfrage und Werte getrennt: Ein bösartiger Wert kann die Abfrage nicht verändern."),
 EX("🎯 Ergebnis Modul 2", """
<p>Erstelle in deinem Repository einen Ordner <code>database/</code> mit:</p>
<ul><li><code>schema.sql</code>: die 4 Tabellen (categorie, produit, mouvement_stock, utilisateur);</li>
<li><code>data.sql</code>: mindestens 3 Kategorien, 15 Produkte und 20 Bewegungen;</li>
<li><code>requetes.sql</code>: 10 kommentierte Abfragen (Warnungen, Umsatz pro Monat, Top 5 der Verkäufe …);</li>
<li><code>rapport.py</code>: ein Python-Skript, das die Produkte mit Warnung und den Lagerwert pro Kategorie ausgibt.</li></ul>
"""),
]),
]),
M("Woche 5 bis 8", "Das Framework: FastAPI",
  "Eine professionelle REST-API mit FastAPI, Pydantic, SQLAlchemy und PostgreSQL bauen – getestet und abgesichert.",
  "Eine funktionierende FastAPI-API (Produkt-CRUD, Lagerbewegungen, Warnungen), angebunden an PostgreSQL, mit Validierung, Alembic-Migrationen, Fehlerbehandlung, pytest-Tests und JWT-Authentifizierung.",
[
L("Einführung in FastAPI", [
 G(["Die Rolle eines Web-Frameworks verstehen", "Wissen, warum wir FastAPI wählen", "Ein Projekt anlegen und starten", "Die automatische Dokumentation /docs nutzen"]),
 TX("Framework: Warum FastAPI?", """
<p>Ein <b>Web-Framework</b> übernimmt die „Klempnerarbeit“ (HTTP-Anfragen empfangen, JSON lesen, Antworten senden), damit du nur die Logik deiner Anwendung schreibst.</p>
<table class="tbl">
<tr><th>Framework</th><th>Stärken</th><th>Wann wählen?</th></tr>
<tr><td><b>FastAPI</b></td><td>Modern, schnell, automatische Validierung über Typannotationen, generierte Dokumentation</td><td>REST-API + separates Frontend (unser Fall)</td></tr>
<tr><td><b>Django</b></td><td>„Alles inklusive“: ORM, Admin, Authentifizierung, Templates</td><td>Komplette serverseitig gerenderte Website, Backoffice</td></tr>
<tr><td><b>Flask</b></td><td>Minimalistisch und einfach</td><td>Kleine Dienste, Prototypen</td></tr>
</table>
<p>FastAPI baut auf zwei Bausteinen auf: <b>Pydantic</b> (Datenvalidierung) und <b>Starlette</b> (asynchroner Webserver). Ausgeführt wird die Anwendung von einem <b>ASGI</b>-Server: <b>Uvicorn</b>.</p>
<p><small>Ehrlich gesagt: Auch Django ist auf dem Arbeitsmarkt sehr gefragt. Wer FastAPI beherrscht, kann die Konzepte (Routen, ORM, Migrationen) leicht übertragen.</small></p>
"""),
 CO("Das Projekt anlegen"),
 CO("app/main.py: Hello FastAPI"),
 CO("Den Server starten", "Die Seite <b>/docs</b> wird aus deinem Code und deinen Typannotationen erzeugt: Dort kannst du jede Route direkt ausprobieren, ganz ohne Postman."),
 TX("Abhängigkeiten mit Depends", """
<p>FastAPI hat ein eigenes System für <b>Dependency Injection</b>: Eine Funktion gibt an, was sie braucht, und FastAPI liefert es.</p>
<ul>
<li>eine <b>Datenbank-Session</b>, die pro Anfrage geöffnet und wieder geschlossen wird;</li>
<li>den <b>angemeldeten Benutzer</b>, gelesen aus dem JWT-Token;</li>
<li>eine <b>Rollenprüfung</b> (nur ein <code>ADMIN</code> darf löschen).</li>
</ul>
<pre><code>def lister(db: Session = Depends(get_db)): ...</code></pre>
<p>Alle drei Fälle siehst du in den nächsten Lektionen. Vorteil: In Tests kann man eine Abhängigkeit <b>ersetzen</b> (z. B. durch eine Testdatenbank), ohne die Routen anzufassen.</p>
"""),
 QU("Was ist die Seite /docs einer FastAPI-Anwendung?", ["Eine README-Datei", "Eine interaktive Dokumentation, die automatisch aus dem Code erzeugt wird", "Die offizielle Python-Dokumentation", "Ein Werkzeug zum Debuggen der Datenbank"], "FastAPI erzeugt aus Routen und Typen eine <b>OpenAPI</b>-Spezifikation und zeigt sie mit Swagger UI an."),
 EX("Übung: deine erste Route", """
<ol><li>Lege das Projekt und die Datei <code>app/main.py</code> an.</li>
<li>Füge eine Route <code>GET /api/statut</code> hinzu, die <code>{"statut": "ok", "version": "0.1.0"}</code> zurückgibt.</li>
<li>Füge eine Route <code>GET /api/tva/{prix}</code> hinzu, die den Bruttopreis zurückgibt – standardmäßig mit 20 % MwSt., änderbar über den Parameter <code>?taux=5.5</code>.</li>
<li>Teste beide Routen in <code>/docs</code>, dann commit und push.</li></ol>
"""),
]),
L("Eine REST-API mit Pydantic bauen", [
 G(["REST-Routen entwerfen", "Daten mit Pydantic validieren", "Die richtigen HTTP-Codes zurückgeben", "Routen mit APIRouter organisieren"]),
 TX("Die Routen von LibraStock", """
<table class="tbl">
<tr><th>Methode</th><th>URL</th><th>Aktion</th><th>Code</th></tr>
<tr><td>GET</td><td>/api/produits</td><td>Auflisten</td><td>200</td></tr>
<tr><td>GET</td><td>/api/produits/{id}</td><td>Detail</td><td>200 / 404</td></tr>
<tr><td>POST</td><td>/api/produits</td><td>Anlegen</td><td>201</td></tr>
<tr><td>PUT</td><td>/api/produits/{id}</td><td>Ändern</td><td>200</td></tr>
<tr><td>DELETE</td><td>/api/produits/{id}</td><td>Löschen</td><td>204</td></tr>
<tr><td>GET</td><td>/api/produits/alertes</td><td>Niedriger Bestand</td><td>200</td></tr>
<tr><td>POST</td><td>/api/stock/sortie</td><td>Verkauf</td><td>200 / 409</td></tr>
</table>
<p>URLs bezeichnen <b>Ressourcen</b> (Substantive im Plural), die HTTP-Methode gibt die <b>Aktion</b> an. Es ist genau derselbe Vertrag wie bei der Spring-API im Java-Kurs: Das React-Frontend funktioniert mit beiden.</p>
"""),
 CO("app/schemas.py: die JSON-Daten", "Entsprechen die Daten nicht dem Schema (leerer Name, negativer Preis …), antwortet FastAPI automatisch mit <b>422</b> und den Fehlerdetails. Du schreibst kein einziges Validierungs-<code>if</code>."),
 CO("app/routers/produits.py: ein CRUD (zunächst im Arbeitsspeicher)", "Die <b>Reihenfolge</b> der Routen zählt: <code>/alertes</code> muss vor <code>/{produit_id}</code> stehen, sonst versucht FastAPI, „alertes“ als ID zu lesen."),
 CO("Router einbinden und testen"),
 QU("Welchen HTTP-Code gibt man nach dem erfolgreichen Anlegen eines Produkts zurück?", ["200 OK", "201 Created", "204 No Content", "302 Found"], "<b>201 Created</b> bedeutet, dass eine neue Ressource angelegt wurde. Man setzt ihn mit <code>status_code=201</code>."),
 QU("Was passiert, wenn der Client {\"nom\": \"Stylo\", \"prix\": -3} sendet?", ["Das Produkt wird mit negativem Preis angelegt", "FastAPI antwortet mit 422, ohne die Funktion auszuführen", "Der Server stürzt mit einem 500-Fehler ab", "Der Preis wird durch 0 ersetzt"], "Pydantic validiert die Daten, <i>bevor</i> deine Funktion aufgerufen wird. <code>Field(gt=0)</code> lehnt einen negativen Preis ab → <b>422 Unprocessable Entity</b>."),
 EX("Übung: ein Produkt ändern", """
<ol><li>Füge die Route <code>PUT /api/produits/{produit_id}</code> hinzu, die ein bestehendes Produkt ersetzt.</li>
<li>Sie gibt 404 zurück, wenn das Produkt nicht existiert.</li>
<li>Teste sie in <code>/docs</code>: anlegen, ändern, dann lesen.</li></ol>
"""),
]),
L("SQLAlchemy und PostgreSQL", [
 G(["Die Rolle eines ORM verstehen", "Die Verbindung zu PostgreSQL konfigurieren", "Tabellen mit SQLAlchemy beschreiben", "Das Schema mit Alembic weiterentwickeln"]),
 TX("ORM: Python-Objekte statt SQL", """
<p>Ein <b>ORM</b> (<i>Object-Relational Mapping</i>) verbindet <b>Python-Klassen</b> und <b>SQL-Tabellen</b>:</p>
<div class="flow"><span>🐍 Klasse Produit</span><span class="arrow">⇄ SQLAlchemy ⇄</span><span>🗄️ Tabelle produit</span></div>
<ul>
<li><b>SQLAlchemy</b>: das Standard-ORM in Python (Version 2).</li>
<li><b>psycopg</b>: der Treiber, der mit PostgreSQL spricht.</li>
<li><b>Alembic</b>: <b>Migrationen</b>, also die versionierte Historie der Schemaänderungen (wie Git, aber für die Datenbank).</li>
</ul>
<p>Nicht verwechseln: <b>SQLAlchemy-Modelle</b> (<code>models.py</code>) beschreiben die Tabellen, <b>Pydantic-Schemas</b> (<code>schemas.py</code>) beschreiben das JSON, das mit dem Client ausgetauscht wird.</p>
"""),
 CO("app/database.py: die Verbindung"),
 CO("app/models.py: die Tabellen", "<code>Mapped[int | None]</code> macht die Spalte optional (NULL erlaubt). Der Preis ist in der Datenbank ein <code>Decimal</code> (keine Rundungsfehler); das Pydantic-Schema macht daraus eine JSON-Zahl."),
 CO("Routen mit der Datenbank", "<code>ilike</code> = Suche ohne Beachtung der Groß-/Kleinschreibung. SQLAlchemy erzeugt eine parametrisierte Abfrage: Hier ist keine SQL-Injection möglich."),
 CO("Migrationen mit Alembic", "Lies die erzeugte Migrationsdatei immer, bevor du sie anwendest: Die automatische Erzeugung erkennt nicht alles (z. B. eine umbenannte Spalte)."),
 QU("Was macht db.commit()?", ["Es schickt den Code zu GitHub", "Es bestätigt die Transaktion: Die Änderungen werden wirklich in der Datenbank gespeichert", "Es schließt die Verbindung", "Es legt die Tabellen an"], "Solange kein <code>commit()</code> erfolgt, bleiben die Änderungen in der Transaktion und können rückgängig gemacht werden (<code>rollback()</code>)."),
 QU("Wofür ist Alembic da?", ["JSON validieren", "Änderungen am Datenbankschema versionieren und anwenden", "Die Anwendung ausliefern", "Passwörter hashen"], "Jede Migration ist eine versionierte Datei in Git: Das ganze Team (und die CI) kann genau dasselbe Schema wieder aufbauen."),
 EX("Übung: Warnungen aus der Datenbank", """
<ol><li>Füge die Route <code>GET /api/produits/alertes</code> hinzu, die die Produkte unter dem Mindestbestand zurückgibt, vom niedrigsten zum höchsten Bestand.</li>
<li>Achte auf die Reihenfolge der Routen.</li>
<li>Prüfe das Ergebnis in <code>/docs</code> mit den Daten aus deinem Skript <code>data.sql</code>.</li></ol>
"""),
]),
L("Qualität: Fehler, Tests und Sicherheit", [
 G(["Die Geschäftslogik in einem Service bündeln", "Saubere JSON-Fehler zurückgeben", "Tests mit pytest schreiben", "JWT-Authentifizierung und Rollen verstehen", "Die API von Modul 3 abgeben"]),
 CO("app/services/stock.py: die Geschäftslogik"),
 CO("Die Verkaufsroute und der Fehler 409", "Der Service kümmert sich beim fachlichen Fehler nicht um HTTP: Der Exception-Handler wählt den Code <b>409 Conflict</b>. Das React-Frontend aus Modul 4 erwartet genau diesen 409."),
 CO("tests/test_api.py: Tests mit pytest", "Starte die Tests mit <code>pytest -v</code> (installiere <code>pytest</code> und <code>httpx</code>). Sobald du die Sicherheit hinzufügst, setze die Variable <code>JWT_SECRET</code> und ersetze in der Fixture auch die Abhängigkeit <code>utilisateur_courant</code>. Um PostgreSQL-spezifische Abfragen zu testen, nimm eine echte PostgreSQL-Datenbank – genau das macht die CI in Woche 13."),
 TX("Sicherheit: JWT und Rollen", """
<ol class="steps">
<li>Der Benutzer sendet E-Mail + Passwort an <code>POST /api/auth/login</code>.</li>
<li>Der Server prüft das Passwort (mit Argon2 <b>gehasht</b> gespeichert, nie im Klartext).</li>
<li>Er gibt ein signiertes <b>JWT-Token</b> zurück, das Kennung, Rolle und Ablaufdatum enthält.</li>
<li>Der Client sendet dieses Token bei jeder Anfrage: <code>Authorization: Bearer &lt;token&gt;</code>.</li>
<li>Eine <b>FastAPI-Abhängigkeit</b> prüft Token und Rechte: Ein <code>VENDEUR</code> (Verkäufer) darf verkaufen, nur ein <code>ADMIN</code> darf ein Produkt löschen.</li>
</ol>
<p>Bibliotheken: <b>PyJWT</b> für die Tokens, <b>pwdlib</b> (Argon2) für die Passwörter.</p>
"""),
 CO("app/securite.py: Tokens und Rollen"),
 CO("Die Routen schützen", "Das OAuth2-Formular erwartet <code>username</code> und <code>password</code> (Formularformat): Damit funktioniert der Button <b>Authorize</b> in <code>/docs</code>. Bei der Registrierung: <code>hacheur.hash(mot_de_passe)</code>."),
 QU("Wie speichert man Passwörter?", ["Im Klartext in der Datenbank", "Verschlüsselt mit einem Schlüssel im Code", "Gehasht mit einem Algorithmus wie Argon2 oder bcrypt", "Im JWT-Token"], "Ein Hash ist nicht umkehrbar: Selbst wenn die Datenbank geleakt wird, sind die Passwörter nicht direkt lesbar."),
 EX("🎯 Ergebnis Modul 3", """
<p>Eine FastAPI-API <code>librastock-api</code> mit:</p>
<ul><li>vollständigem CRUD für <b>Produkte</b> und <b>Kategorien</b>;</li>
<li><code>POST /api/stock/entree</code> (Eingang) und <code>POST /api/stock/sortie</code> (Ausgang), jeweils mit gespeicherter Bewegung;</li>
<li><code>GET /api/produits/alertes</code>;</li>
<li>Pydantic-Validierung + sauberen JSON-Fehlern (404, 409, 422);</li>
<li>Alembic-Migrationen;</li>
<li>mindestens 8 erfolgreichen pytest-Tests;</li>
<li>JWT-Login mit den Rollen VENDEUR / ADMIN;</li>
<li>einer README, die erklärt, wie man das Projekt startet.</li></ul>
""", """
Checkliste zur Selbstkontrolle:
[ ] pytest → alle Tests grün
[ ] alembic upgrade head baut die Datenbank von null auf
[ ] Alle Routen in /docs getestet (Button Authorize)
[ ] Kein Passwort und kein Secret im Code (Umgebungsvariablen, .env von Git ignoriert)
[ ] Ein VENDEUR bekommt 403 bei DELETE /api/produits/{id}
[ ] Mehr verkaufen als vorhanden liefert 409 und ändert nichts
"""),
]),
]),
M("Woche 9 bis 12", "Das Frontend",
  "Die Oberfläche von LibraStock mit HTML, CSS und React bauen, angebunden an deine FastAPI-API.",
  "Eine React-App LibraStock: Anmeldung, Produktliste mit Suche, Formular zum Anlegen, Erfassen eines Verkaufs und ein Dashboard der Warnungen, angebunden an deine FastAPI-API.",
["REUSE", "REUSE", "REUSE", "REUSE"]),
M("Woche 13 bis 16", "Automatisierung",
  "Tests, Codequalität und Deployment mit GitHub Actions automatisieren, dann das Abschlussprojekt abgeben.",
  "Eine GitHub-Actions-Pipeline, die bei jedem Push API und Frontend prüft (ruff), testet (pytest) und baut, eine online bereitgestellte Anwendung und ein sauberes Portfolio-Repository (README, Screenshots, Architekturdiagramm).",
[
"REUSE",
L("Pipeline für Python und React", [
 G(["Die Python-API automatisch prüfen und testen", "Eine PostgreSQL-Datenbank in der CI nutzen", "Das React-Frontend automatisch bauen", "Secrets verwalten"]),
 CO(".github/workflows/ci.yml"),
 CO("api/pyproject.toml: die Werkzeuge konfigurieren", "<b>Ruff</b> ist ein sehr schneller Linter: Er meldet unbenutzte Variablen, überflüssige Imports und wahrscheinliche Bugs. <code>ruff format</code> formatiert den Code außerdem automatisch."),
 TX("Secrets", """
<p>Ein Passwort, ein JWT-Signaturschlüssel oder ein Deployment-Token dürfen <b>nie</b> im Code stehen.</p>
<ol class="steps">
<li>Lokal: eine Datei <code>.env</code> (in der <code>.gitignore</code>) und eine versionierte <code>.env.example</code> ohne die echten Werte.</li>
<li>Auf GitHub: <b>Settings → Secrets and variables → Actions → New repository secret</b>.</li>
<li>Im Workflow verwenden: <code>${{ secrets.JWT_SECRET }}</code>. GitHub maskiert es in den Logs.</li>
</ol>
<p>In der CI oben sind die Werte absichtlich Platzhalter (eine Wegwerf-Testdatenbank). Echte Secrets braucht man im <b>Deployment</b>-Schritt.</p>
<p>Bonus: Aktiviere den <b>Branch-Schutz für main</b>, damit nicht gemergt werden kann, solange die CI nicht grün ist.</p>
"""),
 QU("Warum startet die CI einen PostgreSQL-Dienst?", ["Um die Logs von GitHub zu speichern", "Um Migrationen und Tests gegen dieselbe Datenbank wie in Produktion laufen zu lassen", "Um die Website zu hosten", "Weil pytest das verlangt"], "Tests gegen SQLite sind schnell, aber nur eine echte PostgreSQL-Datenbank garantiert, dass Migrationen und spezifische Abfragen funktionieren."),
 QU("Wie verwendet man ein Secret namens DEPLOY_TOKEN in einem Workflow?", ["$DEPLOY_TOKEN", "${{ secrets.DEPLOY_TOKEN }}", "{{ DEPLOY_TOKEN }}", "os.environ[\"DEPLOY_TOKEN\"]"], "Die Ausdruckssyntax von GitHub Actions ist <code>${{ ... }}</code>, und Secrets liegen im Kontext <code>secrets</code>."),
 EX("Übung: Mach die CI absichtlich kaputt", """
<ol><li>Füge den Workflow <code>ci.yml</code> zu deinem Projekt hinzu und pushe auf main: Prüfe im Tab <b>Actions</b>, dass alles grün ist.</li>
<li>Erstelle einen Branch, füge einen unbenutzten Import hinzu, ändere einen Test so, dass er fehlschlägt, und öffne einen <i>Pull Request</i>.</li>
<li>Sieh dir das rote ❌ an: Welcher Schritt schlägt zuerst fehl, ruff oder pytest? Lies die Logs.</li>
<li>Korrigiere (<code>ruff check --fix .</code> hilft), pushe erneut und sieh das ✅.</li></ol>
""", """
Was du dir merken solltest:
- Jeder Push auf den PR startet die CI automatisch neu.
- Der Schritt "Qualité du code" (Codequalität) schlägt zuerst fehl: Die folgenden Schritte laufen nicht mehr.
- Die pytest-Logs zeigen den Namen des Tests, die Zeile und den erwarteten / tatsächlichen Wert.
- Mit Branch-Schutz bleibt der Button "Merge" gesperrt, solange die CI rot ist.
"""),
]),
L("Deployment und Abschlussprojekt", [
 G(["Die API mit Docker containerisieren", "Die ganze Anwendung mit Docker Compose starten", "Online bereitstellen", "Portfolio und Lebenslauf vorbereiten", "Das Abschlussprojekt abgeben"]),
 CO("Dockerfile der API"),
 CO("docker-compose.yml: alles mit einem Befehl starten", "<code>docker compose up -d</code> startet Datenbank und API (die Werte kommen aus der Datei <code>.env</code>). Das gebaute React-Frontend (<code>npm run build</code>) kann von <b>Nginx</b> ausgeliefert oder bei einem statischen Hosting-Dienst gehostet werden."),
 TX("Wo bereitstellen?", """
<table class="tbl">
<tr><th>Teil</th><th>Einfache Optionen für den Einstieg</th></tr>
<tr><td>React-Frontend</td><td>GitHub Pages, Netlify, Vercel</td></tr>
<tr><td>FastAPI-API</td><td>Render, Railway, Fly.io (mit oder ohne Docker) oder ein kleiner VPS mit Nginx</td></tr>
<tr><td>PostgreSQL</td><td>Neon, Supabase oder die verwaltete Datenbank des API-Hosters</td></tr>
</table>
<p>Kostenlose Angebote ändern sich oft (Ruhezustand nach Inaktivität, Speichergrenzen): Prüfe die aktuellen Bedingungen, bevor du dich entscheidest.
Denk daran, <code>DATABASE_URL</code> und <code>JWT_SECRET</code> in den Umgebungsvariablen des Hosters zu setzen und die URL des Frontends in der CORS-Konfiguration zu erlauben.</p>
"""),
 TX("Dein Portfolio", """
<p>Ein Recruiter verbringt etwa eine Minute in deinem Repository. Mach sie wirkungsvoll:</p>
<ul>
<li><b>README</b>: ein Satz, der das Projekt erklärt, ein Screenshot, der Link zur Live-Demo.</li>
<li><b>Architekturdiagramm</b>: React → FastAPI-API → PostgreSQL, mit der CI/CD-Pipeline.</li>
<li><b>Tech-Stack</b> und <b>wie man das Projekt startet</b> – in 3 Befehlen.</li>
<li>Ein grünes <b>CI-Badge</b> oben in der README und der Link zur Seite <code>/docs</code> der Online-API.</li>
<li>Im Lebenslauf: „Entwicklung einer Fullstack-Anwendung (Python 3.12, FastAPI, SQLAlchemy, PostgreSQL, React, Docker, GitHub Actions)“ + Link.</li>
</ul>
"""),
 QU("Warum kopiert man requirements.txt und installiert die Abhängigkeiten, bevor man den restlichen Code kopiert?", ["Damit das Image sicherer ist", "Um den Docker-Cache zu nutzen: Abhängigkeiten werden nur neu installiert, wenn sich requirements.txt ändert", "Weil Python es verlangt", "Um die Tests auszuführen"], "Docker cached jeden Schritt. Ändert sich nur dein Code, wird die Schicht „pip install“ wiederverwendet: Der Build dauert Sekunden statt Minuten."),
 EX("🏁 Abschlussprojekt", """
<p>Dein Repository <code>librastock</code> enthält:</p>
<ul><li><code>api/</code> (FastAPI), <code>web/</code> (React), <code>database/</code> (SQL-Skripte aus Modul 2);</li>
<li><code>docker-compose.yml</code>, um alles lokal zu starten;</li>
<li>eine grüne CI-Pipeline (ruff + Tests + Build) und ein Online-Deployment;</li>
<li>eine Portfolio-README mit Screenshot, Diagramm und Demo-Link.</li></ul>
<p>Präsentiere dein Projekt in 3 Minuten wie in einem Vorstellungsgespräch: das Problem, deine Lösung, der Stack, eine Schwierigkeit und wie du sie gelöst hast.</p>
""", """
Abschluss-Checkliste:
[ ] git clone + docker compose up → die Anwendung läuft
[ ] Grünes CI-Badge in der README
[ ] Live-Demo erreichbar (Frontend + /docs der API)
[ ] Keine Secrets in der Git-Historie
[ ] Du kannst jede Schicht erklären: React → REST/JSON → FastAPI → Pydantic → SQLAlchemy → PostgreSQL
[ ] Du kannst die Pipeline erklären: push → ruff → Tests → Build → Deployment
"""),
]),
]),
]
