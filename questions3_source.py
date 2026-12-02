"""Third question bank (ids 201-300). Writes questions3.json.
Reuses the documentation link map from questions_source.py / questions2_source.py and adds more links."""
import json
from collections import Counter
exec(open('questions2_source.py', encoding='utf-8').read().split('Q = []')[0])  # defines B, U, L
L.update({
'wt':('Working with warehouses','user-guide/warehouses-tasks'),
'ccon':('Controlling cost','user-guide/cost-controlling'),
'dtc':('Understanding data transfer cost','user-guide/cost-understanding-data-transfer'),
'dty':('Summary of data types','sql-reference/intro-summary-data-types'),
'geo':('Geospatial data types','sql-reference/data-types-geospatial'),
'vec':('Vector data type','sql-reference/data-types-vector'),
'ev':('Event tables','developer-guide/logging-tracing/event-table-setting-up'),
'scs':('Snowpark Container Services','developer-guide/snowpark-container-services/overview'),
'csr':('Cortex Search','user-guide/snowflake-cortex/cortex-search/cortex-search-overview'),
'llm':('Cortex LLM functions','user-guide/snowflake-cortex/llm-functions'),
'nb':('Snowflake Notebooks','user-guide/ui-snowsight/notebooks'),
'cli':('Snowflake CLI','developer-guide/snowflake-cli/index'),
'dash':('Snowsight dashboards','user-guide/ui-snowsight-dashboards'),
'ssc':('Snowflake Scripting','developer-guide/snowflake-scripting/index'),
'spy':('Snowpark Python','developer-guide/snowpark/python/index'),
'sgp':('Parameters','sql-reference/parameters'),
'rel':('Snowflake releases','user-guide/intro-releases'),
'sec':('Secondary roles','sql-reference/sql/use-secondary-roles'),
'usr':('User management','user-guide/admin-user-management'),
'cfg':('Configuring access control','user-guide/security-access-control-configure'),
'sess':('Session policies','user-guide/session-policies'),
'oa':('OAuth','user-guide/oauth-intro'),
'pat':('Programmatic access tokens','user-guide/programmatic-access-tokens'),
'etk':('External tokenization','user-guide/security-column-ext-token-intro'),
'agg':('Aggregation policies','user-guide/aggregation-policies'),
'prj':('Projection policies','user-guide/projection-policies'),
'tcn':('Trust Center','user-guide/trust-center/overview'),
'dq':('Data quality and data metric functions','user-guide/data-quality-intro'),
'ddu':('Using masking policies','user-guide/security-column-ddm-use'),
'und':('UNDROP TABLE','sql-reference/sql/undrop-table'),
'tsm':('TABLE_STORAGE_METRICS view','sql-reference/account-usage/table_storage_metrics'),
'au':('Account Usage','sql-reference/account-usage'),
'sg':('SHOW GRANTS','sql-reference/sql/show-grants'),
'tx':('Transactions','sql-reference/transactions'),
'pipem':('Managing Snowpipe','user-guide/data-load-snowpipe-manage'),
'dlts':('Troubleshooting bulk loads','user-guide/data-load-bulk-ts'),
'dtab':('Directory tables','user-guide/data-load-dirtables'),
'ff':('CREATE FILE FORMAT','sql-reference/sql/create-file-format'),
'cil':('COPY INTO <location>','sql-reference/sql/copy-into-location'),
'put':('PUT','sql-reference/sql/put'),
'lst':('LIST','sql-reference/sql/list'),
'rmv':('REMOVE','sql-reference/sql/remove'),
'vld':('VALIDATE','sql-reference/functions/validate'),
'cpipe':('CREATE PIPE','sql-reference/sql/create-pipe'),
'spark':('Snowflake Connector for Spark','user-guide/spark-connector'),
'sal':('SYSTEM$ALLOWLIST','sql-reference/functions/system_allowlist'),
'flat':('FLATTEN','sql-reference/functions/flatten'),
'tcast':('TRY_CAST','sql-reference/functions/try_cast'),
'merge':('MERGE','sql-reference/sql/merge'),
'pivot':('PIVOT','sql-reference/constructs/pivot'),
'smp':('SAMPLE','sql-reference/constructs/sample'),
'cte':('Working with CTEs','user-guide/queries-cte'),
'roll':('GROUP BY ROLLUP','sql-reference/constructs/group-by-rollup'),
'hll':('Estimating distinct values','user-guide/querying-approximate-cardinality'),
'expl':('EXPLAIN','sql-reference/sql/explain'),
'sosc':('SYSTEM$ESTIMATE_SEARCH_OPTIMIZATION_COSTS','sql-reference/functions/system_estimate_search_optimization_costs'),
'tg':('Task graphs','user-guide/tasks-graphs'),
'sm':('Managing streams','user-guide/streams-manage'),
'dtr':('Dynamic table refresh','user-guide/dynamic-tables-refresh'),
'rs':('RESULT_SCAN','sql-reference/functions/result_scan'),
'qi':('Identifier requirements','sql-reference/identifiers-syntax'),
'cshare':('CREATE SHARE','sql-reference/sql/create-share'),
'dsc':('Consuming shared data','user-guide/data-share-consumers'),
'dsu':('DATA_SHARING_USAGE views','sql-reference/data-sharing-usage'),
'mkt':('Snowflake Marketplace','user-guide/data-marketplace'),
'lstg':('Listings for providers','collaboration/provider-listings-about'),
'pl':('About listings','collaboration/collaboration-listings-about'),
})
Q = []
def q(d, text, c, w, e, *docs):
    assert len(w) == 3 and all(k in L for k in docs), text
    Q.append(dict(domain=d, question=text, correct=c, wrong=w, explanation=e,
                  docs=[dict(title=L[k][0], url=U(L[k][1])) for k in docs]))
D1, D2, D3, D4, D5 = 1, 2, 3, 4, 5

# ---- Domain 1 (31)
q(D1,"What is the largest standard virtual warehouse size?","6X-Large",["4X-Large","8X-Large","XX-Large"],"Standard warehouse sizes range from X-Small up to 6X-Large; each step up doubles the compute resources.",'wh')
q(D1,"A warehouse is created with CREATE WAREHOUSE and no size is specified. Which size does it get?","X-Small",["Small","Medium","The size of the account's largest warehouse"],"WAREHOUSE_SIZE defaults to X-Small when it is omitted.",'wt')
q(D1,"What is the default AUTO_SUSPEND time for a warehouse created with SQL?","600 seconds (10 minutes)",["60 seconds","1 hour","Never; it must be set explicitly"],"If AUTO_SUSPEND is not specified, the warehouse suspends after 600 seconds of inactivity.",'wt','wh')
q(D1,"What does the MAX_CONCURRENCY_LEVEL warehouse parameter control?","The number of concurrent SQL statements a cluster accepts before queuing or starting another cluster",["The maximum number of users who can be granted USAGE","The maximum number of tables a query can scan","The maximum number of credits per hour"],"MAX_CONCURRENCY_LEVEL (default 8) sets how many statements run in parallel on a cluster before additional ones queue.",'wt','sgp')
q(D1,"Which parameter limits how long a single SQL statement can run before Snowflake cancels it?","STATEMENT_TIMEOUT_IN_SECONDS",["AUTO_SUSPEND","DATA_RETENTION_TIME_IN_DAYS","MAX_CLUSTER_COUNT"],"STATEMENT_TIMEOUT_IN_SECONDS (default 172800 seconds, or 2 days) aborts statements that run too long and can be set at account, user, session or warehouse level.",'sgp','wt')
q(D1,"What does the term Snowgrid describe?","The cross-region, cross-cloud technology layer that enables data sharing, replication and failover between Snowflake accounts",["A type of multi-cluster warehouse","The Snowflake web interface","A tool that bulk loads files from cloud storage"],"Snowgrid connects Snowflake accounts across regions and clouds, powering sharing, replication and failover.",'kc','rg')
q(D1,"Which statement best describes Snowflake as a Software-as-a-Service (SaaS) offering?","There is no hardware or software for customers to select, install or maintain, and updates are managed by Snowflake",["Customers install Snowflake on their own servers","Customers must schedule and apply software upgrades themselves","Customers manage the underlying cloud storage buckets"],"Snowflake handles infrastructure, tuning and upgrades, so users do not manage hardware or patching.",'kc','rel')
q(D1,"Which of these affects the price per credit Snowflake charges?","The Snowflake edition, the cloud region and whether you buy on demand or pre-purchase capacity",["The number of tables in the account","The number of users in the account","The file formats used for loading"],"The credit price depends on the edition, the region/cloud platform and the purchase model.",'co','ccon')
q(D1,"What is a capacity purchase in Snowflake?","Paying up front for a defined amount of credits and storage, usually at a discount versus on-demand pricing",["A hard limit on warehouse size","A reservation of dedicated physical servers","A free trial of Enterprise edition"],"Capacity contracts pre-purchase usage at a lower effective rate; on-demand is billed in arrears.",'co')
q(D1,"Which activity typically incurs data transfer (egress) charges?","Unloading data from Snowflake to cloud storage in a different region or cloud platform",["Loading files into Snowflake from cloud storage","Running a query in the same region","Creating a new table"],"Data ingress is free; moving data out of Snowflake across regions or clouds is charged.",'dtc')
q(D1,"Which Snowflake data type is designed to store points, lines and polygons on the Earth's surface?","GEOGRAPHY",["VARIANT","OBJECT","BINARY"],"GEOGRAPHY represents spatial objects on a spherical model of the Earth; GEOMETRY uses a planar model.",'geo','dty')
q(D1,"Which Snowflake data type is intended for storing embeddings for similarity search and AI workloads?","VECTOR",["ARRAY of VARCHAR","OBJECT","GEOGRAPHY"],"The VECTOR data type stores fixed-size numeric vectors and supports similarity functions.",'vec','dty')
q(D1,"Which semi-structured data type stores key-value pairs where the keys are strings?","OBJECT",["ARRAY","BINARY","NUMBER"],"OBJECT holds key-value pairs; ARRAY holds ordered values; VARIANT can hold either.",'semi','dty')
q(D1,"How does Snowflake speed up queries on standard tables, given that it has no user-managed indexes?","It prunes micro-partitions using metadata such as min/max values for each column",["It builds B-tree indexes automatically on every column","It requires the user to create secondary indexes","It scans every micro-partition and relies on caching only"],"Micro-partition metadata lets Snowflake skip partitions that cannot match a filter. Hybrid tables are the exception, with indexes for fast point lookups.",'mp','hyb')
q(D1,"What does an external volume store for Iceberg tables?","The cloud storage location and access details where Iceberg data and metadata files are written",["The query history of the table","The warehouse used to refresh the table","The masking policies on the table"],"An external volume is an account-level object that identifies the external cloud storage Snowflake uses for Iceberg tables.",'ice')
q(D1,"What is the purpose of a catalog integration for Iceberg tables?","It tells Snowflake which Iceberg catalog (such as an external REST catalog or object storage) holds the table metadata",["It grants a role access to a warehouse","It stores the encryption keys of the table","It schedules automatic clustering"],"A catalog integration identifies the Iceberg catalog source so Snowflake can read the table metadata.",'ice')
q(D1,"What is Snowpark Container Services?","A way to run containerized applications and jobs on Snowflake-managed compute pools",["A service that bulk-loads Docker images into tables","A feature that replicates databases to Docker","A replacement for virtual warehouses in all queries"],"Snowpark Container Services lets you deploy and run containers (services and jobs) inside Snowflake on compute pools.",'scs')
q(D1,"What is Cortex Search used for?","Building low-latency search over text data, combining vector and keyword search, for example for RAG applications",["Scheduling tasks in a graph","Encrypting data at rest","Replicating databases to another region"],"Cortex Search is a managed search service that supports hybrid vector and keyword retrieval over Snowflake data.",'csr')
q(D1,"A team uses Snowflake Cortex LLM functions. Where do the models run?","Inside Snowflake, so the data stays within Snowflake's governance boundary",["On a third-party server chosen by the user","Only on the user's laptop","Only in a separate external function"],"Cortex hosts the models in Snowflake so you can call them from SQL without moving data out.",'llm','ai')
q(D1,"What are Snowflake Notebooks?","An interactive, cell-based development environment inside Snowsight for SQL, Python and Markdown",["A paper-based audit log","A type of table that stores free text","A command-line driver for loading files"],"Notebooks run in Snowsight and let you mix SQL, Python and documentation in one place.",'nb')
q(D1,"What is the Snowflake CLI?","An open-source command-line tool for developing and deploying Snowflake apps and running SQL (the snow command)",["A web console inside Snowsight","A tool that only exports data to CSV","A replacement for the Snowflake Connector for Python"],"Snowflake CLI (snow) manages development workflows such as Streamlit apps, Native Apps and Snowpark objects, and also runs SQL.",'cli')
q(D1,"What does an event table store?","Log messages, traces and other telemetry captured from your Snowflake code, such as UDFs and procedures",["Rows of change data captured from another table","The results of the most recent query","Share consumer lists"],"An event table has a predefined structure to collect logs, trace events and metrics emitted by your code.",'ev')
q(D1,"Which Snowsight feature lets you combine charts and tiles built from queries into a single view?","Dashboards",["Resource monitors","Network policies","Directory tables"],"Snowsight dashboards arrange tiles of charts and tables created from SQL queries.",'dash','ssw')
q(D1,"Which statement about Snowflake Open Catalog is correct?","It is a managed service for Apache Polaris, an open catalog for Apache Iceberg tables",["It is a list of all databases in an organization","It is a catalog of Marketplace listings","It only supports tables stored inside Snowflake's own storage layer"],"Snowflake Open Catalog is Snowflake's hosted Polaris catalog, letting multiple engines read and write Iceberg tables.",'ice')
q(D1,"What happens when you load JSON into a VARIANT column?","Snowflake stores it in an optimized columnar form, extracting commonly used paths so they can be queried efficiently",["The JSON is rejected unless a schema is defined first","The JSON is converted into one VARCHAR column per key","The JSON is stored as uncompressed text outside Snowflake"],"VARIANT data is stored in the same compressed columnar micro-partitions; Snowflake optimizes common paths where possible.",'semi','qs')
q(D1,"Which statement requires a running virtual warehouse to execute?","INSERT INTO a table from a SELECT statement",["CREATE TABLE","SHOW TABLES","DROP TABLE"],"Queries and DML that process table data need warehouse compute. Metadata operations and most DDL are handled by the cloud services layer.",'wh','kc')
q(D1,"How does Snowflake deliver software updates?","Through regular releases applied automatically with no downtime and no action by customers",["By requiring a maintenance window and an account shutdown","By asking each customer to download and install patches","Only once a year, after the customer approves each change"],"Snowflake releases weekly updates transparently; behavior changes are bundled and announced separately.",'rel')
q(D1,"What does it mean that Snowpark DataFrames are lazily evaluated?","The operations are only executed in Snowflake when an action such as collect or show is called",["Every method call runs a query immediately","Results are always computed on the client machine","They can only be used on empty tables"],"Snowpark builds up a query and sends it to Snowflake for execution when an action requires results.",'sp','spy')
q(D1,"What is a Snowflake schema?","A logical grouping of database objects such as tables and views inside a database",["A physical server cluster","A copy of a database in another region","A type of virtual warehouse"],"Databases contain schemas, which in turn contain tables, views, stages and other objects.",'kc')
q(D1,"Which feature is available in every Snowflake edition, including Standard?","Secure data sharing",["Multi-cluster warehouses","Materialized views","Time Travel of up to 90 days"],"Secure data sharing is available in all editions; multi-cluster warehouses, materialized views and 90-day Time Travel need Enterprise or higher.",'ed','dsi')
q(D1,"What is Snowflake Scripting?","An extension to Snowflake SQL that adds procedural logic such as variables, branching, loops and exception handling",["A tool for loading CSV files","A client driver for Python","A language for defining virtual warehouses"],"Snowflake Scripting lets you write stored procedures and anonymous blocks directly in SQL.",'ssc','sproc')

# ---- Domain 2 (20)
q(D2,"What does USE SECONDARY ROLES ALL do in a session?","It lets the session use the combined privileges of the primary role and all other roles granted to the user",["It disables the current primary role","It grants the user ACCOUNTADMIN temporarily","It copies privileges to the PUBLIC role"],"With secondary roles active, privileges from all of the user's roles are available, while new objects are owned by the primary role.",'sec','ac')
q(D2,"Which user property determines the role that is active when a user logs in?","DEFAULT_ROLE",["DEFAULT_WAREHOUSE","MUST_CHANGE_PASSWORD","LOGIN_NAME"],"The user's default role becomes the primary role at the start of a session unless another is specified.",'usr','ac')
q(D2,"How many roles can own a given object at one time?","One",["Two (a primary and a secondary owner)","Any number of roles","Exactly the roles in the role hierarchy above it"],"Each object has a single owning role; ownership can be transferred with GRANT OWNERSHIP.",'ac','acc')
q(D2,"What does a session policy let an administrator configure?","Idle timeout for sessions in Snowflake clients and Snowsight",["The IP addresses allowed to connect","The micro-partition size for tables","Masking for columns"],"Session policies set how long a session can sit idle before the user must authenticate again.",'sess')
q(D2,"What is OAuth used for in Snowflake?","Letting a client application access Snowflake on behalf of a user using tokens, without sharing the user's password",["Encrypting data in micro-partitions","Replicating a database to another region","Loading files from a stage"],"Snowflake supports OAuth with Snowflake OAuth and external OAuth providers for delegated access.",'oa','conn')
q(D2,"What are programmatic access tokens (PATs) used for?","Authenticating scripts and applications to Snowflake without a password",["Granting access to Time Travel data","Unloading files to a stage","Defining row access policies"],"A PAT is a token tied to a user that applications can use in place of a password for programmatic access.",'pat','usr')
q(D2,"Which user type is intended for service accounts that connect programmatically and do not sign in with passwords?","SERVICE",["PERSON","GUEST","READER"],"TYPE = SERVICE is for non-human users and uses key-pair, PAT or OAuth authentication instead of passwords.",'usr','kp')
q(D2,"What does external tokenization do?","It lets a third-party tokenization service replace sensitive values before they are loaded, with a masking policy detokenizing them at query time",["It encrypts files with a key stored in Snowflake only","It copies data to an external stage","It blocks all queries from external IP addresses"],"External tokenization uses an external function and a masking policy so only authorized roles see the original values.",'etk','ddm')
q(D2,"What does an aggregation policy do?","It requires queries on a table to aggregate results over a minimum number of rows, preventing row-level access",["It joins two tables automatically","It chooses the clustering key","It restricts access to specific warehouses"],"Aggregation policies enforce a minimum group size so users can see only aggregated data.",'agg')
q(D2,"What does a projection policy control?","Whether a column can appear in the output of a query, while still being usable in filters and joins",["Which rows a role can see","How long data is retained","Which IP addresses can connect"],"A projection policy prevents a column from being selected but still allows it to be used for filtering and joining.",'prj')
q(D2,"What is the Snowflake Trust Center used for?","Evaluating the account against security best practices and benchmarks with scanners and reporting findings",["Sharing data with other accounts","Loading files from a stage","Monitoring warehouse queuing"],"The Trust Center runs scanner packages (for example CIS benchmarks) and highlights security risks.",'tcn')
q(D2,"What are data metric functions (DMFs) used for?","Measuring data quality on tables and views, for example counting nulls or duplicates, on a schedule",["Billing credits to departments","Compressing micro-partitions","Authenticating users"],"DMFs, including system-provided ones, measure the quality of data and can be scheduled and monitored.",'dq')
q(D2,"A masking policy should reveal the real value only to a specific role. Which function can the policy body use to decide?","CURRENT_ROLE() or IS_ROLE_IN_SESSION()",["CURRENT_WAREHOUSE()","LAST_QUERY_ID()","RANDOM()"],"Masking policies commonly use CURRENT_ROLE() or IS_ROLE_IN_SESSION() in a CASE expression to choose between the real and the masked value.",'ddu','ddm')
q(D2,"Which system role holds the privilege to create network policies by default?","SECURITYADMIN",["SYSADMIN","USERADMIN","PUBLIC"],"The CREATE NETWORK POLICY privilege is granted to SECURITYADMIN, which sits above USERADMIN in the role hierarchy.",'np','ac')
q(D2,"Which parameter sets how many days of Time Travel history is retained for an object?","DATA_RETENTION_TIME_IN_DAYS",["FAILSAFE_DAYS","MIN_DATA_RETENTION","STATEMENT_TIMEOUT_IN_SECONDS"],"DATA_RETENTION_TIME_IN_DAYS can be set at account, database, schema or table level.",'ttv','sgp')
q(D2,"Which Account Usage view shows how much storage a table uses in active data, Time Travel and Fail-safe?","TABLE_STORAGE_METRICS",["LOGIN_HISTORY","WAREHOUSE_METERING_HISTORY","ACCESS_HISTORY"],"TABLE_STORAGE_METRICS reports bytes for active data, Time Travel and Fail-safe per table.",'tsm','tsc')
q(D2,"How long do most ACCOUNT_USAGE views retain historical data?","365 days (1 year)",["7 days","14 days","Forever"],"Account Usage views keep history for 1 year, but data can lag by up to a few hours.",'au')
q(D2,"Which describes Snowflake's encryption key hierarchy?","A hierarchy in which a root key protects account master keys, which protect table master keys and file keys",["One shared key for all customers","A single key stored on each virtual warehouse","Keys supplied by the customer for every file"],"Snowflake uses a hierarchical key model with automatic rotation, and Tri-Secret Secure adds a customer-managed key.",'enc')
q(D2,"Which command shows the privileges granted to a role?","SHOW GRANTS TO ROLE <role_name>",["SHOW ROLES LIKE <role_name>","DESCRIBE ROLE <role_name>","LIST @<role_name>"],"SHOW GRANTS TO ROLE lists the privileges and roles granted to that role.",'sg','ac')
q(D2,"An object tag is set on a table. What happens to its columns?","They inherit the tag unless a different value is set on them",["They are not affected by tags","Tag values are deleted when a column is added","The tag applies only to data in other accounts"],"Tags are inherited down the object hierarchy, so tags on a database apply to its schemas, tables and columns.",'tag')

# ---- Domain 3 (18)
q(D3,"Which statement about table stages is true?","Each table has one automatically, and it cannot be altered or dropped",["It must be created with CREATE STAGE","It can be shared by many tables","It supports only external cloud storage"],"A table stage is created with the table, referenced as @%table_name, and cannot be altered or dropped.",'stc','cs')
q(D3,"Which command lists the files currently in a stage?","LIST @my_stage",["SHOW FILES @my_stage","SELECT * FROM STAGE my_stage","DESCRIBE LOAD @my_stage"],"LIST (or LS) returns the files in an internal or external stage.",'lst','cs')
q(D3,"Which command removes files from a stage?","REMOVE @my_stage/file.csv",["DROP FILE @my_stage","TRUNCATE @my_stage","DELETE FROM @my_stage"],"REMOVE (or RM) deletes staged files and is used to clean up after loading.",'rmv','cs')
q(D3,"What is the default value of MAX_FILE_SIZE when unloading with COPY INTO <location>?","16 MB",["1 GB","5 MB","There is no limit by default"],"Unloaded files are capped at 16 MB by default; it can be increased up to 5 GB depending on the cloud platform.",'cil','unc')
q(D3,"What is a directory table?","An object that stores metadata about the files in a stage and can be queried with SQL",["A table listing all roles in the account","A table that stores query results","A catalog of Marketplace listings"],"A directory table is an implicit object layered on a stage, listing file paths and metadata.",'dtab','uns')
q(D3,"What is the default ON_ERROR behavior for a pipe created with CREATE PIPE?","SKIP_FILE",["ABORT_STATEMENT","CONTINUE","SKIP_FILE_100%"],"Unlike bulk loading (ABORT_STATEMENT), Snowpipe skips a file that has errors by default.",'cpipe','spi')
q(D3,"Which two mechanisms can notify Snowpipe that new files are available?","Cloud storage event notifications and calls to the Snowpipe REST endpoints",["Time Travel and Fail-safe","Streams and dynamic tables","SCIM and OAuth"],"Auto-ingest uses cloud events; the REST API (insertFiles) lets an application tell Snowpipe about files explicitly.",'pa','spi')
q(D3,"Which statement creates a pipe that loads new files from a stage into a table?","CREATE PIPE my_pipe AS COPY INTO my_table FROM @my_stage",["CREATE PIPELINE my_pipe FROM @my_stage","CREATE TASK my_pipe AS COPY ...","CREATE STREAM my_pipe ON STAGE @my_stage"],"A pipe object wraps a COPY INTO <table> statement that Snowpipe runs when files arrive.",'cpipe','spi')
q(D3,"A CSV file has values enclosed in double quotes that can contain commas. Which file format option handles this?","FIELD_OPTIONALLY_ENCLOSED_BY = '\"'",["SKIP_HEADER = 1","RECORD_DELIMITER = ','","TRIM_SPACE = TRUE"],"Setting the enclosing character tells Snowflake that delimiters inside quotes are part of the value.",'ff','prep')
q(D3,"Which file format option skips the first line of a CSV file containing column names?","SKIP_HEADER = 1",["HEADER = TRUE","IGNORE_FIRST = 1","PARSE_HEADER = FALSE"],"SKIP_HEADER specifies the number of lines to skip at the start of each file.",'ff')
q(D3,"Which COPY INTO <table> option loads only files whose names match a regular expression?","PATTERN",["FILES_LIKE","MATCH_BY_COLUMN_NAME","VALIDATION_MODE"],"PATTERN restricts the load to staged files whose paths match the given regular expression.",'copy')
q(D3,"A load fails because the file has more columns than the target table. Which file format option controls this check?","ERROR_ON_COLUMN_COUNT_MISMATCH",["SKIP_BLANK_LINES","TRIM_SPACE","NULL_IF"],"By default the number of columns in the file must match the table; setting it to FALSE relaxes the check.",'ff','dlts')
q(D3,"A JSON file contains one large array wrapping many records. Which file format option loads each element as a separate row?","STRIP_OUTER_ARRAY = TRUE",["ENABLE_OCTAL","ALLOW_DUPLICATE","IGNORE_UTF8_ERRORS"],"STRIP_OUTER_ARRAY removes the outer brackets so each array element becomes its own row.",'ff','semi')
q(D3,"Which COPY INTO <location> option writes unloaded files into a folder structure based on column values?","PARTITION BY",["CLUSTER BY","GROUP BY","SPLIT BY"],"PARTITION BY lets you write unloaded data into paths such as date=2024-01-01/ based on an expression.",'cil','unl')
q(D3,"Which connector allows Apache Spark to read from and write to Snowflake tables?","The Snowflake Connector for Spark",["The SnowCD connector","The Snowflake Connector for Excel","The SCIM connector"],"The Spark connector exposes Snowflake tables as Spark DataFrames, with query pushdown.",'spark','drv')
q(D3,"Which system function returns the hostnames and ports that must be allowed through a firewall to reach Snowflake?","SYSTEM$ALLOWLIST",["SYSTEM$CLUSTERING_INFORMATION","SYSTEM$PIPE_STATUS","SYSTEM$WHITELIST_LOG"],"SYSTEM$ALLOWLIST lists the endpoints for the account, and SnowCD can check connectivity to them.",'sal','cd')
q(D3,"How are files stored in an internal stage protected?","They are automatically encrypted by Snowflake",["They are stored unencrypted unless the user sets a key","They are encrypted only if the user uploads them with PUT -e","They are encrypted only on Business Critical"],"Files in internal stages are always encrypted at rest and during transfer.",'stc','enc')
q(D3,"What is the default compression when unloading CSV files with COPY INTO <location>?","gzip",["No compression","bzip2","Zstandard"],"COMPRESSION defaults to AUTO, which compresses unloaded delimited files with gzip.",'cil','unc')

# ---- Domain 4 (21)
q(D4,"What does the EXPLAIN command return?","The logical execution plan of a query without running it",["The rows returned by the query","The warehouse credits a query will cost","The contents of the result cache"],"EXPLAIN shows the plan Snowflake would use, which helps spot problems before running a long query.",'expl','qp')
q(D4,"What is a common table expression (CTE)?","A named temporary result set defined with WITH that a query can refer to",["A persisted copy of a table","A cache of query results shared across users","A type of clustering key"],"CTEs make complex queries more readable and can be referenced multiple times in the main statement.",'cte')
q(D4,"Which statement inserts, updates or deletes rows in a target table based on matching rows in a source in a single operation?","MERGE",["COPY INTO","TRUNCATE","UNDROP"],"MERGE compares source and target on a join condition and applies the matching WHEN MATCHED and NOT MATCHED actions.",'merge')
q(D4,"What does the PIVOT operator do?","It rotates unique values from a column into multiple columns, aggregating the result",["It converts columns into JSON","It sorts rows by a column","It splits a table into partitions"],"PIVOT turns row values into columns, using an aggregate function to fill the cells.",'pivot')
q(D4,"Which clause returns a random subset of rows from a table, for quick exploration?","SAMPLE (or TABLESAMPLE)",["LIMIT RANDOM","SKIP","FETCH ALL"],"SAMPLE returns a percentage or a fixed number of rows, which is useful on large tables.",'smp')
q(D4,"What does GROUP BY ROLLUP produce?","Aggregates at each grouping level plus subtotals and a grand total",["Only the grand total","A random sample of groups","Aggregates sorted by size"],"ROLLUP adds subtotal rows for each level of the hierarchy of grouping columns, plus an overall total.",'roll')
q(D4,"Which function estimates the number of distinct values quickly using the HyperLogLog algorithm?","APPROX_COUNT_DISTINCT",["COUNT(DISTINCT) with a hint","ESTIMATE_DISTINCT","HLL_RESET"],"APPROX_COUNT_DISTINCT uses much less memory and time than an exact distinct count, with a small error.",'hll')
q(D4,"What does TRY_CAST return if the value cannot be converted to the target data type?","NULL",["An error that aborts the query","The original string","Zero"],"TRY_CAST returns NULL instead of raising an error, which is helpful for dirty data.",'tcast')
q(D4,"Which function helps estimate the cost of enabling the search optimization service on a table?","SYSTEM$ESTIMATE_SEARCH_OPTIMIZATION_COSTS",["SYSTEM$CLUSTERING_INFORMATION","SYSTEM$ALLOWLIST","SYSTEM$PIPE_STATUS"],"The function estimates build and maintenance costs before you enable the service.",'sosc','so')
q(D4,"How can a task run without using a user-managed warehouse?","Create it as a serverless task by omitting the WAREHOUSE parameter, so Snowflake manages the compute",["Set AUTO_SUSPEND = 0","Run it only with a multi-cluster warehouse","Tasks always need a user-managed warehouse"],"Serverless tasks use Snowflake-managed compute that is sized automatically and billed by usage.",'tk','tg')
q(D4,"How do you make a task run only after another task finishes?","Define it with the AFTER clause so it depends on a predecessor task in a task graph",["Give both tasks the same name","Set both to the same CRON schedule","Tasks cannot depend on each other"],"A task graph has a root task with a schedule, and child tasks use AFTER to run when their predecessors complete.",'tg','tk')
q(D4,"Which function lets a task check whether a stream has new change data before it runs?","SYSTEM$STREAM_HAS_DATA",["SYSTEM$STREAM_STATUS","SYSTEM$CLUSTERING_INFORMATION","SYSTEM$PIPE_STATUS"],"A task's WHEN SYSTEM$STREAM_HAS_DATA('stream') clause skips runs when there is nothing to process.",'tk','sm')
q(D4,"Which metadata columns does a standard stream add to the rows it returns?","METADATA$ACTION, METADATA$ISUPDATE and METADATA$ROW_ID",["METADATA$FILENAME and METADATA$FILE_ROW_NUMBER","LAST_QUERY_ID and QUERY_TAG","CLUSTER_KEY and PARTITION_ID"],"Streams expose the type of change and a row id through these columns; METADATA$FILENAME belongs to staged file metadata.",'st','sm')
q(D4,"Which clause schedules a task to run every day at 09:00 UTC?","SCHEDULE = 'USING CRON 0 9 * * * UTC'",["SCHEDULE = 'DAILY 9AM'","FREQUENCY = '0 9 * * *' UTC","RUN_AT = '09:00'"],"Tasks use SCHEDULE with either a fixed interval in minutes or a cron expression with a time zone.",'tk','tg')
q(D4,"Which WHERE clause is most likely to allow micro-partition pruning on a DATE column order_date?","WHERE order_date = '2024-05-01'",["WHERE TO_VARCHAR(order_date) = '2024-05-01'","WHERE UPPER(order_date::STRING) LIKE '%05-01'","WHERE order_date IS NOT DISTINCT FROM RANDOM()"],"Filtering directly on the column lets Snowflake compare against micro-partition min/max metadata; wrapping the column in functions usually prevents pruning.",'mp','pqe')
q(D4,"In Query Profile, which pane helps you find the operators that take the most time?","Most Expensive Nodes",["Share Consumers","Result cache","Masking details"],"The Query Profile overview highlights the most expensive nodes by percentage of execution time.",'qp','pqe')
q(D4,"What is the default transaction isolation level in Snowflake, and what is the default autocommit setting?","READ COMMITTED, with autocommit enabled",["SERIALIZABLE, with autocommit disabled","READ UNCOMMITTED, with autocommit enabled","REPEATABLE READ, with autocommit disabled"],"Snowflake supports READ COMMITTED and statements run in their own transaction by default (AUTOCOMMIT = TRUE).",'tx')
q(D4,"Which window function returns the value from a previous row in the partition?","LAG",["LEAD","NTILE","ROW_NUMBER"],"LAG looks back a number of rows, and LEAD looks forward.",'win')
q(D4,"What does OUTER => TRUE do in a FLATTEN call?","Keeps rows whose array or object is empty, returning NULL for the flattened columns",["Flattens the array twice","Sorts the output","Makes the query run on a larger warehouse"],"Without OUTER, rows with empty or NULL input produce no output rows.",'flat','semi')
q(D4,"A table is created with the column name \"CustomerName\" (in double quotes). How must you refer to it later?","With the same quotes and exact case: \"CustomerName\"",["customername in any case","CUSTOMERNAME without quotes","By position only"],"Unquoted identifiers are stored in uppercase and are case-insensitive, but quoted identifiers are case-sensitive.",'qi')
q(D4,"Which function lets you query the results of a previously run query as if it were a table?","RESULT_SCAN",["TABLE_RESULT","LAST_RESULT","CACHE_READ"],"RESULT_SCAN(LAST_QUERY_ID()) returns the stored result of an earlier query, such as SHOW or DESCRIBE.",'rs','pr')

# ---- Domain 5 (10)
q(D5,"Which operation is NOT supported on a database created from a share?","Cloning it",["Querying it","Joining its tables with local tables","Creating a view in a local database that selects from it"],"Shared databases are read-only for consumers; they can be queried but not cloned or modified.",'dsc','dsi')
q(D5,"A consumer receives a share. Can the consumer share the data again with another account?","No, a database created from a share cannot be shared onward",["Yes, with a reader account only","Yes, if it has ACCOUNTADMIN","Yes, after cloning it"],"Only the provider's data can be shared by the provider; consumers cannot re-share shared databases.",'dsc','dsi')
q(D5,"What is a private listing?","A listing offered only to specific Snowflake accounts that the provider chooses",["A listing visible only to the provider","A listing that cannot include data","A listing that is billed in dollars only"],"Private listings target selected consumers, while public listings are visible on the Snowflake Marketplace.",'lstg','pl')
q(D5,"How can a provider charge for data on the Snowflake Marketplace?","By publishing a paid listing, with billing handled through Snowflake",["By asking consumers to send checks","By sharing the database without a listing","By using a reader account"],"Providers can offer free or paid listings, and Snowflake handles usage and billing for paid listings.",'mkt','lstg')
q(D5,"Which command lets a provider see both the shares it created and the shares it received?","SHOW SHARES",["SHOW LISTINGS ONLY","SHOW PIPES","SHOW STREAMS"],"SHOW SHARES lists outbound shares (kind OUTBOUND) and inbound shares (kind INBOUND).",'cshare','dsi')
q(D5,"A provider no longer wants a consumer account to access a share. What can the provider do?","Remove the consumer account from the share, or drop the share",["Ask the consumer to delete its warehouse","Delete the consumer's account","Nothing, access cannot be revoked"],"Because no data is copied, removing the account from the share (or dropping the share) ends access immediately.",'cshare','dsp')
q(D5,"Where can providers see how consumers use their listings?","The SNOWFLAKE.DATA_SHARING_USAGE views",["INFORMATION_SCHEMA.QUERY_HISTORY","The WAREHOUSE_LOAD_HISTORY view","The SHOW SHARES output only"],"Provider usage views such as LISTING_ACCESS_HISTORY report consumer activity on listings and shares.",'dsu','lstg')
q(D5,"A provider shares one secure view with many consumers but wants each consumer account to see only its own rows. What can it use in the view?","CURRENT_ACCOUNT() in the view's filter",["CURRENT_WAREHOUSE()","LAST_QUERY_ID()","CURRENT_REGION()"],"Secure views can compare a column to CURRENT_ACCOUNT() so that each consumer sees only the rows meant for it.",'dsp','rap')
q(D5,"Which privilege must a role have to create a database from a share?","IMPORT SHARE",["USAGE on the share","CREATE SHARE","MANAGE GRANTS"],"IMPORT SHARE is a global privilege normally held by ACCOUNTADMIN, required to create a database from an inbound share.",'dsc','dsg')
q(D5,"What does request-based access to a listing mean?","Consumers ask the provider for access, and the provider approves or denies each request",["Consumers get the data instantly with no provider involvement","Consumers must pay before requesting","The listing is hidden from consumers"],"With a request flow, the provider reviews consumers' requests before granting access to the data.",'pl','lstg')

assert len(Q) == 100, len(Q)
cnt = Counter(x['domain'] for x in Q)
print(len(Q), sorted(cnt.items()))
assert dict(cnt) == {1: 31, 2: 20, 3: 18, 4: 21, 5: 10}, cnt
names = {1: "Snowflake AI Data Cloud Features & Architecture", 2: "Account Management & Data Governance",
         3: "Data Loading, Unloading & Connectivity", 4: "Performance Optimization, Querying & Transformation",
         5: "Data Collaboration"}
for i, x in enumerate(Q, 201):
    x['id'] = i
    x['domainName'] = names[x['domain']]
json.dump({"exam": "SnowPro Core COF-C03 practice (bank 3)", "domains": names, "questions": Q},
          open('questions3.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
