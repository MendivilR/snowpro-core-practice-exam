import json
B="https://docs.snowflake.com/en/"
U=lambda p:B+p
L={
'kc':('Key concepts and architecture','user-guide/intro-key-concepts'),
'ed':('Snowflake editions','user-guide/intro-editions'),
'reg':('Supported regions','user-guide/intro-regions'),
'cp':('Supported cloud platforms','user-guide/intro-cloud-platforms'),
'org':('Organizations','user-guide/organizations'),
'acid':('Account identifiers','user-guide/admin-account-identifier'),
'wh':('Virtual warehouses overview','user-guide/warehouses-overview'),
'mc':('Multi-cluster warehouses','user-guide/warehouses-multicluster'),
'g2':('Gen2 warehouses','user-guide/warehouses-gen2'),
'mp':('Micro-partitions and clustering','user-guide/tables-micro-partitions'),
'tt':('Temporary and transient tables','user-guide/tables-temp-transient'),
'ext':('External tables','user-guide/tables-external-intro'),
'ice':('Apache Iceberg tables','user-guide/tables-iceberg'),
'mv':('Materialized views','user-guide/views-materialized'),
'ssw':('Snowsight','user-guide/ui-snowsight-gs'),
'sql':('SnowSQL','user-guide/snowsql'),
'sp':('Snowpark','developer-guide/snowpark/index'),
'na':('Native Apps','developer-guide/native-apps/native-apps-about'),
'ai':('Cortex AI functions','user-guide/snowflake-cortex/aisql'),
'cc':('Understanding compute cost','user-guide/cost-understanding-compute'),
'co':('Understanding overall cost','user-guide/cost-understanding-overall'),
'rm':('Resource monitors','user-guide/resource-monitors'),
'bud':('Budgets','user-guide/budgets'),
'ac':('Access control overview','user-guide/security-access-control-overview'),
'acc':('Access control considerations','user-guide/security-access-control-considerations'),
'acp':('Access control privileges','user-guide/security-access-control-privileges'),
'mfa':('Multi-factor authentication','user-guide/security-mfa'),
'scim':('SCIM','user-guide/scim'),
'np':('Network policies','user-guide/network-policies'),
'enc':('End-to-end encryption','user-guide/security-encryption-end-to-end'),
'ddm':('Dynamic data masking','user-guide/security-column-ddm-intro'),
'rap':('Row access policies','user-guide/security-row-intro'),
'tag':('Object tagging','user-guide/object-tagging'),
'ttv':('Time Travel','user-guide/data-time-travel'),
'fs':('Fail-safe','user-guide/data-failsafe'),
'cl':('Cloning','user-guide/object-clone'),
'rep':('Database replication','user-guide/database-replication-intro'),
'dlo':('Data loading overview','user-guide/data-load-overview'),
'dlb':('Bulk loading','user-guide/data-load-bulk'),
'spi':('Snowpipe','user-guide/data-load-snowpipe-intro'),
'sps':('Snowpipe Streaming','user-guide/data-load-snowpipe-streaming-overview'),
'prep':('Preparing files','user-guide/data-load-prepare'),
'stc':('Stage considerations','user-guide/data-load-considerations-stage'),
'cs':('Create stage','user-guide/data-load-local-file-system-create-stage'),
'copy':('COPY INTO <table>','sql-reference/sql/copy-into-table'),
'tr':('Transforming data during a load','user-guide/data-load-transform'),
'unl':('Unloading overview','user-guide/data-unload-overview'),
'unc':('Unloading considerations','user-guide/data-unload-considerations'),
'semi':('Semi-structured data','user-guide/semistructured-intro'),
'qs':('Querying semi-structured data','user-guide/querying-semistructured'),
'uns':('Unstructured data','user-guide/unstructured-intro'),
'conn':('Connecting to Snowflake','user-guide/connecting'),
'drv':('Drivers','developer-guide/drivers'),
'pqe':('Exploring query performance','user-guide/performance-query-exploring'),
'qp':('Query Profile','user-guide/ui-query-profile'),
'pr':('Using persisted query results','user-guide/querying-persisted-results'),
'ck':('Clustering keys','user-guide/tables-clustering-keys'),
'ci':('SYSTEM$CLUSTERING_INFORMATION','sql-reference/functions/system_clustering_information'),
'so':('Search optimization service','user-guide/search-optimization-service'),
'qas':('Query acceleration service','user-guide/query-acceleration-service'),
'st':('Streams','user-guide/streams-intro'),
'tk':('Tasks','user-guide/tasks-intro'),
'dt':('Dynamic tables','user-guide/dynamic-tables-about'),
'udf':('UDF overview','developer-guide/udf/udf-overview'),
'sproc':('Stored procedures','developer-guide/stored-procedure/stored-procedures-overview'),
'dsi':('Secure data sharing','user-guide/data-sharing-intro'),
'dsg':('Getting started with sharing','user-guide/data-sharing-gs'),
'dsp':('Sharing as a provider','user-guide/data-sharing-provider'),
'rdr':('Reader accounts','user-guide/data-sharing-reader-create'),
'dx':('Data exchange','user-guide/data-exchange'),
'act':('Account Usage / Activity','user-guide/ui-snowsight-activity'),
}
Q=[]
def q(d,text,c,w,e,*docs):
    assert len(w)==3 and all(k in L for k in docs),(text)
    Q.append(dict(domain=d,question=text,correct=c,wrong=w,explanation=e,docs=[dict(title=L[k][0],url=U(L[k][1])) for k in docs]))
D1,D2,D3,D4,D5=1,2,3,4,5
# ---- Domain 1 (31)
q(D1,"Which three layers make up Snowflake's architecture?","Database storage, query processing (virtual warehouses) and cloud services",["Ingestion, transformation and serving","Storage, networking and application","Metadata, compute and edge caching"],"Storage, compute and cloud services are separate, independently scalable layers.",'kc')
q(D1,"Which layer handles authentication, metadata management, query optimization and access control?","Cloud services layer",["Database storage layer","Virtual warehouse layer","Client driver layer"],"The cloud services layer coordinates the whole system, including authentication, metadata, optimization and access control.",'kc')
q(D1,"Snowflake's architecture is best described as a hybrid of which two designs?","Shared-disk and shared-nothing",["Shared-memory and shared-disk","Shared-nothing and peer-to-peer","Client-server and mainframe"],"Central storage is accessible to all compute nodes (shared-disk), while queries run on MPP clusters where each node holds part of the data locally (shared-nothing).",'kc')
q(D1,"What is the minimum Snowflake edition that supports multi-cluster warehouses?","Enterprise",["Standard","Business Critical","Virtual Private Snowflake only"],"Multi-cluster warehouses are available from Enterprise edition upward.",'ed','mc')
q(D1,"Which edition is the minimum for Tri-Secret Secure and private connectivity to the Snowflake service?","Business Critical",["Standard","Enterprise","Any edition with a Time Travel extension"],"Business Critical adds enhanced security features such as Tri-Secret Secure and private connectivity, plus compliance support (HIPAA, PCI).",'ed')
q(D1,"Which edition is the lowest that allows Time Travel retention of up to 90 days?","Enterprise",["Standard","Any edition if you pay extra","Only Virtual Private Snowflake"],"Standard supports up to 1 day of Time Travel; Enterprise and above support up to 90 days.",'ed','ttv')
q(D1,"What happens to credit consumption per hour each time you increase a warehouse size by one step (for example Small to Medium)?","It doubles",["It increases by 10%","It stays the same","It increases by a fixed 2 credits"],"Credits per hour double with each size increase (X-Small = 1, Small = 2, Medium = 4, and so on).",'wh','cc')
q(D1,"How many credits per hour does a running X-Small warehouse consume?","1",["0.5","2","4"],"X-Small is the smallest standard size and uses 1 credit per hour while running.",'wh')
q(D1,"Many users run queries at the same time and queries are queuing. What is the best fix?","Use a multi-cluster warehouse to scale out",["Always scale up to a bigger warehouse size","Increase Time Travel retention","Add a clustering key to every table"],"Multi-cluster warehouses add clusters to handle concurrency; a bigger size helps individual complex queries, not concurrency.",'mc')
q(D1,"In a multi-cluster warehouse, what does Auto-scale mode do?","Starts and stops clusters between the minimum and maximum based on load",["Runs all clusters at all times","Resizes the warehouse to a larger size when it is busy","Suspends the warehouse after every query"],"Maximized mode runs the maximum number of clusters; Auto-scale starts or shuts down clusters as needed.",'mc')
q(D1,"What is the purpose of the AUTO_SUSPEND property of a virtual warehouse?","Suspends the warehouse after a set period of inactivity so it stops consuming credits",["Deletes the warehouse after a set number of queries","Moves the warehouse to another region","Stops cloud services from billing"],"A suspended warehouse does not consume credits; AUTO_RESUME restarts it when a query arrives.",'wh')
q(D1,"Which describes Snowflake micro-partitions?","Immutable, columnar storage units of roughly 50-500 MB of uncompressed data",["Mutable row-based blocks of exactly 16 MB","User-defined partitions created with PARTITION BY","Files stored only in external stages"],"Snowflake automatically divides tables into micro-partitions; they are immutable and stored in columnar form.",'mp')
q(D1,"Which statement about temporary tables is true?","They exist only for the session and have no Fail-safe period",["They are visible to all sessions until dropped","They have 7 days of Fail-safe","They can only be created on Business Critical edition"],"Temporary tables persist only for the session in which they were created and are not protected by Fail-safe.",'tt')
q(D1,"What distinguishes a transient table from a permanent table?","Transient tables have no Fail-safe and Time Travel of at most 1 day",["Transient tables disappear at the end of the session","Transient tables cannot be queried by other users","Transient tables are stored outside Snowflake"],"Transient tables persist until dropped but skip Fail-safe, reducing storage cost.",'tt')
q(D1,"Which is true of external tables?","Data stays in an external stage (cloud storage) and the table is read-only",["Data is copied into Snowflake storage and can be updated","They support Time Travel and Fail-safe","They can only hold structured CSV data"],"External tables expose files in an external stage as a read-only table; metadata is stored in Snowflake.",'ext')
q(D1,"What is the main characteristic of a secure view?","Its definition is hidden from users who do not own it, and it avoids some optimizer-based data exposure",["It is always materialized","It encrypts the underlying data with a separate key","It can only be queried by ACCOUNTADMIN"],"Secure views protect the view definition and data exposure; they are required for sharing views.",'mv')
q(D1,"Which statement about materialized views is correct?","Snowflake keeps them up to date automatically using background serverless maintenance",["They must be refreshed manually with a task","They never consume credits","They are available on Standard edition"],"Materialized views store precomputed results and are maintained by Snowflake at a serverless compute cost; they require Enterprise edition or higher.",'mv','ed')
q(D1,"Which Snowflake interface is the web-based UI for running queries and managing objects?","Snowsight",["SnowSQL","Snowpark","SnowCD"],"Snowsight is the web interface; SnowSQL is a command-line client.",'ssw')
q(D1,"What is SnowSQL?","A command-line client for connecting to Snowflake and running SQL and DDL",["A browser-based worksheet editor","A library for building DataFrames","A serverless ingestion service"],"SnowSQL is the CLI client.",'sql')
q(D1,"What is Snowpark?","A set of libraries and runtimes for processing data in Snowflake using languages like Python, Java and Scala",["A service that loads files continuously","A cloud storage format","A tool for managing network policies"],"Snowpark offers a DataFrame-style API whose operations are pushed down to run in Snowflake compute.",'sp')
q(D1,"How do Snowflake Native Apps work?","Providers package apps and share them via listings; the app runs inside the consumer's account",["Apps run only in the provider's account and send results out","They are installed on the consumer's laptop","They require a reader account"],"Native Apps let providers distribute data and logic that run in the consumer account.",'na')
q(D1,"What do Snowflake Cortex AI functions such as AI_COMPLETE allow you to do?","Call LLM-powered capabilities directly from SQL",["Automatically resize warehouses","Replicate databases across clouds","Encrypt data with customer keys"],"Cortex AI functions expose generative AI and ML capabilities as SQL functions running in Snowflake.",'ai')
q(D1,"Which role is used to create and manage multiple accounts in a Snowflake organization?","ORGADMIN",["SYSADMIN","SECURITYADMIN","USERADMIN"],"ORGADMIN manages the organization, including creating accounts and viewing organization-level usage.",'org')
q(D1,"Where does a Snowflake account reside?","In a single region of a single cloud platform",["In all regions of one cloud simultaneously","In multiple clouds at once","In the region of the user's browser"],"Each account is hosted on one cloud platform (AWS, Azure or GCP) in one region.",'reg','cp')
q(D1,"What is the preferred format of a Snowflake account identifier?","organization_name-account_name",["account_name.region.cloud only","ORGADMIN-username","warehouse_name.account_name"],"The preferred identifier combines organization name and account name.",'acid')
q(D1,"Which cloud platforms can host Snowflake accounts?","AWS, Microsoft Azure and Google Cloud Platform",["AWS only","AWS and Oracle Cloud only","On-premises data centers only"],"Snowflake runs on the three major public clouds.",'cp')
q(D1,"How are compute and storage billed in Snowflake?","Compute in credits; storage per terabyte per month",["Both in credits per query","Compute per terabyte; storage in credits","A flat annual fee per user"],"Virtual warehouse and serverless compute consume credits, while storage is charged per TB of average monthly data.",'co','cc')
q(D1,"What can a resource monitor do?","Notify and/or suspend warehouses when a credit quota is reached",["Rewrite slow queries","Increase warehouse size automatically","Delete unused tables"],"Resource monitors track credit usage and trigger actions such as notify, suspend, or suspend immediately.",'rm')
q(D1,"What is the purpose of Snowflake budgets?","Set a monthly spending limit and get notifications for an account or a group of objects",["Allocate micro-partitions to tables","Control warehouse auto-suspend","Limit the number of users per role"],"Budgets monitor credit usage against a monthly limit and send alerts.",'bud')
q(D1,"What are Apache Iceberg tables in Snowflake?","Tables that use the open Iceberg format with data stored in cloud storage",["Tables that always require Fail-safe","Temporary tables for sessions","Virtual tables created from views"],"Iceberg tables follow the open Apache Iceberg spec and can be Snowflake- or externally-managed.",'ice')
q(D1,"Cloud services usage is billed only when it exceeds what threshold?","10% of the daily warehouse credit usage",["50% of storage cost","1% of monthly usage","It is always billed in full"],"Cloud services consumption up to 10% of daily virtual warehouse usage is free.",'cc')
# ---- Domain 2 (20)
q(D2,"Which access control models does Snowflake combine?","Discretionary access control (DAC) and role-based access control (RBAC)",["Mandatory access control only","Attribute-based access control only","Identity-based network ACLs"],"Objects have an owner who can grant access (DAC), and privileges are granted to roles assigned to users (RBAC).",'ac')
q(D2,"To whom are privileges on securable objects granted in Snowflake's RBAC model?","Roles, which are then granted to users",["Users directly","Warehouses","Network policies"],"Privileges are assigned to roles, and roles are assigned to users or other roles.",'ac')
q(D2,"Which system role is designed to create and manage users and roles?","USERADMIN",["SYSADMIN","ORGADMIN","PUBLIC"],"USERADMIN has CREATE USER and CREATE ROLE privileges.",'ac')
q(D2,"Which role can manage grants globally (MANAGE GRANTS) and inherits USERADMIN?","SECURITYADMIN",["SYSADMIN","ACCOUNTADMIN only","PUBLIC"],"SECURITYADMIN has MANAGE GRANTS and is the parent of USERADMIN.",'ac','acc')
q(D2,"Which role encapsulates SYSADMIN and SECURITYADMIN and should be used sparingly?","ACCOUNTADMIN",["PUBLIC","ORGADMIN","USERADMIN"],"ACCOUNTADMIN is the top-level account role; limit its use and assign it to few users.",'ac','acc')
q(D2,"What is true about the PUBLIC role?","It is automatically granted to every user and role",["It can only be granted by ORGADMIN","It has all account privileges","It is only available in Business Critical"],"Objects owned by or granted to PUBLIC are available to everyone.",'ac')
q(D2,"What does a managed access schema change?","Only the schema owner (or a role with MANAGE GRANTS) can grant privileges on objects in it",["Object owners can no longer query their objects","The schema becomes read-only","Time Travel is disabled in the schema"],"In managed access schemas, privilege grants are centralized instead of being controlled by each object owner.",'acp')
q(D2,"What is the purpose of future grants?","Automatically grant privileges on objects created later in a schema or database",["Schedule a grant to expire in the future","Grant privileges to future users","Delay Time Travel retention"],"Future grants apply privileges to objects as they are created.",'acp')
q(D2,"How does role inheritance work?","A role granted to another role passes its privileges to the parent role",["Child roles inherit parent privileges","Roles never inherit privileges","Only SYSADMIN can inherit"],"Privileges flow up the hierarchy: the parent role gets the privileges of the roles granted to it.",'ac')
q(D2,"What does multi-factor authentication (MFA) add to Snowflake sign-in?","A second verification factor in addition to the password",["IP allow lists","Encryption of query results","Automatic role switching"],"MFA requires an additional verification factor such as an authenticator app or passkey.",'mfa')
q(D2,"What does SCIM support in Snowflake?","Automated user and role provisioning from an identity provider",["Network traffic encryption","Bulk data loading","Replication between accounts"],"SCIM lets an IdP create, update and deactivate users and groups in Snowflake.",'scim')
q(D2,"What does a network policy do?","Allows or blocks access based on IP addresses",["Restricts which roles can create warehouses","Encrypts connections","Controls data sharing"],"Network policies define allowed and blocked IP lists, applicable at account, user or integration level.",'np')
q(D2,"What does Tri-Secret Secure provide?","A composite key combining a Snowflake-maintained key with a customer-managed key",["Three copies of data in three regions","Triple replication of Fail-safe","Three-factor authentication"],"It lets customers control access to their data via their own key, in Business Critical edition and above.",'enc','ed')
q(D2,"What does dynamic data masking do?","Applies a masking policy to a column so the values returned depend on the querying role",["Permanently overwrites the column data","Encrypts a table at rest","Hides tables from SHOW commands"],"Masking policies are evaluated at query time; underlying data is unchanged.",'ddm')
q(D2,"What does a row access policy control?","Which rows are returned to a query based on conditions such as the current role",["Which columns are visible","Which warehouses a role can use","How many rows can be loaded"],"Row access policies filter rows at query time.",'rap')
q(D2,"What are Snowflake object tags?","Key-value metadata attached to objects, useful for classification and governance",["Network labels for IP ranges","Automatic backup markers","SQL comments stored in Fail-safe"],"Tags can classify data and be used with tag-based masking.",'tag')
q(D2,"What is the default Time Travel retention period for permanent objects?","1 day",["0 days","7 days","90 days"],"The default is 1 day; Enterprise and above may extend up to 90 days.",'ttv')
q(D2,"What is Fail-safe?","A 7-day, non-configurable recovery period after Time Travel, accessible only by Snowflake",["A user-controlled 90-day backup","A feature to clone databases","A replication feature"],"Fail-safe is for disaster recovery by Snowflake support and applies to permanent tables.",'fs')
q(D2,"What is zero-copy cloning?","Creating a clone that initially shares the same underlying storage as the source",["Duplicating all data immediately","Exporting data to a stage","Copying only metadata with no data access"],"Clones reference existing micro-partitions; storage is added only as data diverges.",'cl')
q(D2,"How does the ACCOUNT_USAGE schema differ from INFORMATION_SCHEMA?","ACCOUNT_USAGE has some latency but longer retention (up to 365 days)",["It is real-time with short retention","It only contains warehouse metadata","It is only available in Standard edition"],"SNOWFLAKE.ACCOUNT_USAGE views have latency and long retention; INFORMATION_SCHEMA is current with shorter history.",'act')
# ---- Domain 3 (18)
q(D3,"Which method uses a user-provided virtual warehouse to load staged files in batches?","COPY INTO <table>",["Snowpipe","Snowpipe Streaming","Directory tables"],"Bulk loading with COPY INTO runs on a virtual warehouse; Snowpipe uses serverless compute.",'dlb','dlo')
q(D3,"What compute does Snowpipe use?","Serverless, Snowflake-managed compute",["A user-provided warehouse","The cloud services layer only","Client-side compute"],"Snowpipe loads continuously using serverless resources and is billed per usage.",'spi')
q(D3,"What is Snowpipe Streaming designed for?","Low-latency row-level ingestion without staging files",["Bulk loading of large files","Unloading data to cloud storage","Copying data between accounts"],"Snowpipe Streaming writes rows directly to tables with very low latency.",'sps')
q(D3,"Which are internal stage types in Snowflake?","User, table and named internal stages",["User, external and warehouse stages","Table, schema and database stages","Named, shared and reader stages"],"Each user and table gets an implicit stage; named stages are created explicitly.",'cs','stc')
q(D3,"How do you reference a user stage in SQL?","@~",["@%","@@","$stage"],"@~ refers to the user stage, @% to a table stage.",'cs')
q(D3,"What does the PUT command do?","Uploads local files to an internal stage",["Downloads files from a stage","Loads a stage into a table","Unloads a table to a stage"],"PUT is run from a client like SnowSQL to upload; GET downloads files.",'cs','dlb')
q(D3,"What compressed file size does Snowflake recommend for bulk loading?","About 100-250 MB",["1-10 MB","1-5 GB","Exactly 16 MB"],"Files of 100-250 MB compressed let loads parallelize efficiently.",'prep')
q(D3,"For how long does COPY INTO <table> remember which files were loaded?","64 days",["24 hours","7 days","365 days"],"Load metadata is kept for 64 days, preventing duplicate loads of the same file during this window.",'copy','dlb')
q(D3,"What is the default ON_ERROR behavior of COPY INTO <table> for bulk loading?","ABORT_STATEMENT",["CONTINUE","SKIP_FILE","SKIP_FILE_10"],"By default a bulk COPY aborts when it finds an error in a file.",'copy')
q(D3,"What does VALIDATION_MODE do in COPY INTO <table>?","Validates the staged files and returns errors without loading data",["Loads data twice","Forces reload of files","Compresses the staged files"],"VALIDATION_MODE checks the files without loading data.",'copy')
q(D3,"When would you use the FORCE copy option?","To load files again even if they were already loaded",["To abort a load on error","To purge the stage","To load only new files"],"FORCE=TRUE ignores load metadata and reloads files.",'copy')
q(D3,"Which of these can you do while loading data using COPY INTO <table>?","Reorder, omit or cast columns using a SELECT query on the staged files",["Join two tables","Create indexes","Update existing rows"],"COPY transformations support column reordering, casts and other simple transformations.",'tr')
q(D3,"Which command unloads data from a table to a stage or cloud location?","COPY INTO <location>",["PUT","INSERT OVERWRITE","SELECT INTO"],"COPY INTO <location> writes query results or table data to files.",'unl')
q(D3,"By default, how does COPY INTO <location> write output?","Into multiple files in parallel",["Into a single file","Into one file per row","Directly into another table"],"Use SINGLE=TRUE to produce a single file.",'unl','unc')
q(D3,"Which function converts a nested array into rows?","FLATTEN",["PARSE_JSON","OBJECT_CONSTRUCT","SPLIT_PART"],"FLATTEN is used with LATERAL to explode arrays or objects.",'qs')
q(D3,"How do you access a nested JSON field in a VARIANT column?","With colon and dot notation, such as col:address.city",["With square brackets only","With the -> operator","It cannot be queried without flattening"],"Path notation lets you traverse JSON elements.",'qs','semi')
q(D3,"Which feature catalogs files in a stage so you can query metadata about unstructured data?","Directory table",["Materialized view","Dynamic table","Row access policy"],"Directory tables store file-level metadata for a stage.",'uns')
q(D3,"Which standard drivers can applications use to connect to Snowflake?","JDBC and ODBC, plus language drivers like Python and Node.js",["Only SnowSQL","Only Snowsight","Only REST over unencrypted HTTP"],"Snowflake provides drivers and connectors for many languages.",'conn','drv')
# ---- Domain 4 (21)
q(D4,"How long are persisted query results available for reuse by default?","24 hours",["1 hour","7 days","Until the warehouse suspends"],"The result cache keeps results 24 hours, extendable each time reused up to 31 days.",'pr')
q(D4,"When can Snowflake reuse a cached query result?","The same query is run again and the underlying data has not changed",["Any query on the same table","Only when run by ACCOUNTADMIN","Only while the warehouse is running"],"Reuse requires an identical query and unchanged data (with appropriate privileges).",'pr')
q(D4,"What happens to the local disk cache of a warehouse when it suspends?","It is cleared",["It is saved to cloud storage","It is moved to another warehouse","Nothing"],"The data cache lives on SSD of the running nodes and is lost on suspension.",'pr','wh')
q(D4,"Which queries can often be answered from metadata without using a warehouse?","COUNT(*), MIN and MAX on a whole table",["Complex joins","Queries with window functions","Queries that filter on VARIANT"],"Snowflake keeps statistics per micro-partition in cloud services.",'pr')
q(D4,"In Query Profile, large 'bytes spilled to remote storage' indicates what?","The warehouse is too small for the query's memory needs",["The result cache is being used","Too many clusters","Clustering is optimal"],"Spilling means intermediate data did not fit in memory; scaling up may help.",'qp','pqe')
q(D4,"In Query Profile, what does a ratio of partitions scanned close to partitions total suggest?","Poor pruning",["Excellent pruning","Result cache hit","Query acceleration in use"],"Scanning most micro-partitions means filters didn't prune effectively.",'qp','mp')
q(D4,"Queries are waiting in the queue during busy periods. Which option best reduces queueing?","Multi-cluster warehouse",["Clustering keys","Search optimization","Longer Time Travel"],"Additional clusters absorb concurrency.",'mc','pqe')
q(D4,"When is a clustering key most useful?","On very large tables with queries that filter on specific columns",["On tiny tables","On every table by default","For temporary tables only"],"Clustering improves pruning on large tables.",'ck')
q(D4,"Which function returns clustering quality information for a table?","SYSTEM$CLUSTERING_INFORMATION",["SHOW CLUSTERS","GET_DDL","SYSTEM$PIPE_STATUS"],"It returns clustering depth and overlap statistics.",'ci')
q(D4,"How is Automatic Clustering performed?","By Snowflake using serverless compute in the background",["Manually using a warehouse","By client drivers","Only during loads"],"It reclusters tables automatically and is billed as serverless credits.",'ck')
q(D4,"Which service best speeds up selective point lookup queries on large tables?","Search optimization service",["Query acceleration service","Resource monitors","Fail-safe"],"Search optimization builds a persistent structure to find rows fast.",'so')
q(D4,"What does the query acceleration service do?","Offloads parts of eligible large scans to serverless compute",["Caches results for 31 days","Creates indexes","Suspends warehouses faster"],"QAS adds serverless compute for outlier queries.",'qas')
q(D4,"What does a stream do?","Records DML changes (inserts, updates, deletes) made to a table (change data capture)",["Streams files into a stage","Copies a table to another account","Runs scheduled SQL"],"A stream tracks change data from an offset.",'st')
q(D4,"What does a stream actually store?","An offset pointing to a position in the table's version history, not a copy of the data",["A full copy of the table","Only the latest row","Files in an external stage"],"Streams add no storage of their own beyond metadata and offset.",'st')
q(D4,"What can a task do?","Run SQL (or call a procedure) on a schedule or trigger, optionally as a DAG",["Capture table changes","Cache results","Replicate databases"],"Tasks automate SQL execution and can form dependency graphs.",'tk')
q(D4,"What does the TARGET_LAG parameter of a dynamic table define?","How fresh the table's data should be relative to its base tables",["The size of the warehouse","The Time Travel period","The number of clusters"],"Dynamic tables are declarative and refresh to meet a target lag.",'dt')
q(D4,"How does a stored procedure differ from a UDF?","A procedure is called with CALL and can run SQL statements; a UDF returns a value used in SQL expressions",["A UDF can create tables; a procedure cannot","Procedures cannot use Python","They are identical"],"UDFs are used in queries; procedures run logic and administrative operations.",'sproc','udf')
q(D4,"By default, which rights does a stored procedure run with?","Owner's rights",["Caller's rights","ACCOUNTADMIN","No rights"],"Owner's rights is default; caller's rights must be specified.",'sproc')
q(D4,"What does a user-defined table function (UDTF) return?","Zero or more rows (a table)",["A single scalar","A file","An error"],"UDTFs return tabular results.",'udf')
q(D4,"When are materialized views a good fit?","Repeated queries over slowly changing data that need expensive aggregations",["Frequently updated small tables","One-off ad hoc queries","Tables without queries"],"MVs precompute results and are maintained automatically.",'mv')
q(D4,"What is the cost of reusing a persisted query result?","No warehouse credits are consumed",["Credits equal to the original query","Half the credits","Storage credits"],"Result cache hits are served by cloud services without a warehouse.",'pr')
# ---- Domain 5 (10)
q(D5,"What happens to data when it is shared using Snowflake secure data sharing?","No data is copied or moved; consumers query the provider's data in place",["A full copy is created for the consumer","Data is exported to cloud storage","Data is encrypted and emailed"],"Sharing uses metadata to give access to the provider's storage.",'dsi')
q(D5,"How does a consumer use a share?","Creates a read-only database from the share",["Imports the share into an existing schema","Clones the share","Loads it with COPY INTO"],"The shared database is read-only for consumers.",'dsg')
q(D5,"Who pays for compute when a consumer with their own account queries shared data?","The consumer",["The provider","Snowflake","Split equally"],"Consumers use their own warehouses and pay for that compute.",'dsi')
q(D5,"What is a reader account?","A Snowflake account managed by the provider for consumers who do not have their own account",["An account with only SELECT on all data","A replica of the provider account","A free trial account"],"The provider creates and pays for compute in reader accounts.",'rdr')
q(D5,"Which object can a provider add to a share?","A secure view",["A standard view","A temporary table","A stream on a standard view"],"Secure views (not standard views) can be shared.",'dsp')
q(D5,"What is required to share data with an account in a different region or cloud?","Replicate the data to that region/cloud",["Nothing; share directly","Export CSV files","Use a reader account only"],"Cross-region sharing uses replication.",'rep','dsi')
q(D5,"What is the Snowflake Marketplace used for?","Discovering and accessing third-party data, apps and services via listings",["Buying warehouses","Provisioning accounts","Managing network policies"],"Listings offer free or paid data products.",'dx')
q(D5,"What is a private data exchange?","A private hub where invited members share and discover data",["A public marketplace listing","A network policy","A replication group"],"Exchanges let an organization control sharing with chosen members.",'dx')
q(D5,"Where does a Native App run?","In the consumer's account",["Only in the provider's account","On the client machine","In a reader account only"],"Native Apps run in the consumer account while protecting provider IP.",'na')
q(D5,"What do consumers see when the provider updates shared data?","The changes immediately, as sharing is live",["Changes after a nightly copy","Nothing until reshared","Only after cloning"],"Because no copy is made, consumers always see current data.",'dsi')
from collections import Counter
print(len(Q),Counter(x['domain'] for x in Q))
names={1:"Snowflake AI Data Cloud Features & Architecture",2:"Account Management & Data Governance",3:"Data Loading, Unloading & Connectivity",4:"Performance Optimization, Querying & Transformation",5:"Data Collaboration"}
for i,x in enumerate(Q,1): x['id']=i; x['domainName']=names[x['domain']]
json.dump({"exam":"SnowPro Core COF-C03 practice","domains":names,"questions":Q},open('questions.json','w'),indent=1,ensure_ascii=False)
