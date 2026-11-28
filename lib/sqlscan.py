
# -*- coding: utf-8 -*-

from pathlib import Path
import re
import requests

from .tmp import color as _


class sqli_scan(object):

    TIMEOUT = 10

    @property
    def error(self):
        return {
            "Syntax error": r"Syntax error",
            "Server Error": r"Server Error",
            "ZIMBRA-WEB-MAIL-01": r"zimbra_user",
            "ZIMBRA-WEB-MAIL-02": r"zimbra_ldap_password",
            "ZIMBRA-WEB-MAIL-03": r"ldap_replication_password",
            "ZIMBRA-WEB-MAIL-04": r"ldap_root_password",
            "ZIMBRA-WEB-MAIL-05": r"ldap_nginx_password",
            "ZIMBRA-WEB-MAIL-06": r"mailboxd_keystore_password",
            "ZIMBRA-WEB-MAIL-07": r"zimbra_mysql_password",
            "ZIMBRA-WEB-MAIL-08": r"zimbra_root_password",
            "ZIMBRA-WEB-MAIL-09": r"mysql_root_password",
            "ZIMBRA-WEB-MAIL-10": r"mailboxd_truststore_password",
            "ZIMBRA-WEB-MAIL-11": r"ldap_postfix_password",
            "ZIMBRA-WEB-MAIL-12": r"ldap_amavis_password",

            "MARIA-DB": r"MariaDB server version for the right syntax",

            "MYSQL-01": r"You have an error in your SQL syntax;",
            "MYSQL-02": r"Warning: mysql_",
            "MYSQL-03": r"function.mysql",
            "MYSQL-04": r"MySQL result index",
            "MYSQL-05": r"MySQL Error",
            "MYSQL-06": r"MySQL ODBC",
            "MYSQL-07": r"MySQL Driver",
            "MYSQL-08": r"mysqli.query",
            "MYSQL-09": r"num_rows",
            "MYSQL-10": r"mysql error:",
            "MYSQL-11": r"supplied argument is not a valid MySQL result resource",
            "MYSQL-12": r"on MySQL result index",
            "MYSQL-13": r"Error Executing Database Query",
            "MYSQL-14": r"mysql_",
            "MYSQL-15": r"mysql_fetch_array\(\)",
            "MYSQL-16": r"mysql_fetch",

            "MICROSOFT-01": r"Microsoft JET Database",
            "MICROSOFT-02": r"ADODB.Recordset",
            "MICROSOFT-03": r"Unclosed quotation mark",
            "MICROSOFT-04": r"500 - Internal server error",
            "MICROSOFT-05": r"Microsoft OLE DB Provider",
            "MICROSOFT-06": r"Unclosed quotes",
            "MICROSOFT-07": r"ADODB.Command",
            "MICROSOFT-08": r"ADODB.Field error",
            "MICROSOFT-09": r"Microsoft VBScript",
            "MICROSOFT-10": r"Microsoft OLE DB Provider for SQL Server",
            "MICROSOFT-11": r"Unclosed quotation mark",
            "MICROSOFT-12": r"Microsoft OLE DB Provider for Oracle",
            "MICROSOFT-13": r"Active Server Pages error",
            "MICROSOFT-14": r"OLE/DB provider returned message",
            "MICROSOFT-15": r"OLE DB Provider for ODBC",
            "MICROSOFT-16": r"error '800a0d5d'",
            "MICROSOFT-17": r"error '800a000d'",
            "MICROSOFT-18": r"Unclosed quotation mark after the character string",
            "MICROSOFT-19": r"\[Microsoft\]\[SQL Server Native Client 11.0\]\[SQL Server\]",
            "MICROSOFT-20": r"Warning: odbc_",

            "ORACLE-01": r"ORA-00921: unexpected end of SQL command",
            "ORACLE-02": r"ORA-01756",
            "ORACLE-03": r"ORA-",
            "ORACLE-04": r"Oracle ODBC",
            "ORACLE-05": r"Oracle Error",
            "ORACLE-06": r"Oracle Driver",
            "ORACLE-07": r"Oracle DB2",
            "ORACLE-08": r"Error ORA-",
            "ORACLE-09": r"SQL command not properly ended",

            "DB2-01": r"DB2 ODBC",
            "DB2-02": r"DB2 error",
            "DB2-03": r"Driver",

            "ODBC-01": r"ODBC SQL",
            "ODBC-02": r"ODBC DB2",
            "ODBC-03": r"ODBC Driver",
            "ODBC-05": r"Microsoft Access",
            "ODBC-06": r"Oracle",
            "ODBC-07": r"Microsoft Access Driver",
            "ODBC-08": r"OLE DB Provider for ODBC",

            "POSTGRESQL-01": r"Warning: pg_",
            "POSTGRESQL-02": r"PostgreSql Error:",
            "POSTGRESQL-03": r"function.pg",
            "POSTGRESQL-04": r"Supplied argument is not a valid PostgreSQL result",
            "POSTGRESQL-05": r"PostgreSQL query failed: ERROR: parser: parse error",
            "POSTGRESQL-06": r"pg_",

            "SYBASE-01": r"Warning: sybase_",
            "SYBASE-02": r"function\.sybase",
            "SYBASE-03": r"Sybase result index",
            "SYBASE-04": r"Sybase Error:",
            "SYBASE-05": r"Sybase: Server message:",
            "SYBASE-06": r"\[Sybase\]\[ODBC Driver\]:",
            "SYBASE-07": r"sybase_",

            "JDBC_CFM-01": r"Error Executing Database Query",
            "JDBC_CFM-02": r"SQLServer JDBC Driver",
            "JDBC_CFM-03": r"JDBC SQL",
            "JDBC_CFM-04": r"JDBC Oracle",
            "JDBC_CFM-05": r"JDBC MySQL",
            "JDBC_CFM-06": r"JDBC Error",
            "JDBC_CFM-07": r"JDBC Driver",

            "PHP-ERROR-01": r"Warning: include",
            "PHP-ERROR-02": r"Fatal error: include",
            "PHP-ERROR-03": r"Warning: require",
            "PHP-ERROR-04": r"Fatal error: require",
            "PHP-ERROR-05": r"ADODB_Exce2ption",
            "PHP-ERROR-06": r"Warning: include\(",
            "PHP-ERROR-07": r"Warning: require_once\(",
            "PHP-ERROR-08": r"function.include",
            "PHP-ERROR-09": r"Disallowed Parent Path",
            "PHP-ERROR-10": r"function.require",
            "PHP-ERROR-11": r"Warning: main\(",
            "PHP-ERROR-12": r"Warning: session_start\(\)",
            "PHP-ERROR-13": r"Warning: getimagesize\(\)",
            "PHP-ERROR-14": r"Warning: array_merge\(\)",
            "PHP-ERROR-15": r"Warning: preg_match\(\)",
            "PHP-ERROR-16": r"GetArray\(\)",
            "PHP-ERROR-17": r"FetchRow\(\)",
            "PHP-ERROR-18": r"Warning: preg_",
            "PHP-ERROR-19": r"Warning: ociexecute\(\)",
            "PHP-ERROR-20": r"Warning: ocifetchstatement\(\)",

            "ASP-ERROR-01": r"Version Information: Microsoft \.NET Framework",
            "ASP-ERROR-02": r"ASP.NET is configured to show verbose error messages",
            "ASP-ERROR-03": r"BOF or EOF",
            "ASP-ERROR-04": r"Unclosed quotation mark",
            "ASP-ERROR-05": r"Error converting data type varchar to numeric",

            "INDEFINITE-01": r"Input string was not in a correct format",
            "INDEFINITE-02": r"An illegal character has been found in the statement",
            "INDEFINITE-03": r"Invalid Querystring",
            "INDEFINITE-04": r"Fatal error",
            "INDEFINITE-05": r"Incorrect syntax near",
        }

    def scan(self, url):
        self.url = url

        print(f"\n{_.B}[URL]{_.W} : {url}")

        try:
            # This legacy scanner is intentionally limited to
            # explicit, authorized laboratory targets.
            response = requests.get(
                url,
                timeout=self.TIMEOUT
            )
            response.raise_for_status()

        except requests.exceptions.Timeout:
            print(f"{_.R}[-]{_.W} Request timed out.")
            return False

        except requests.exceptions.RequestException as exc:
            print(f"{_.R}[-]{_.W} HTTP request failed: {exc}")
            return False

        findings = []

        for code, pattern in self.error.items():
            try:
                if re.search(pattern, response.text, re.IGNORECASE):
                    findings.append(code)
            except re.error:
                continue

        if findings:
            print(f"\n{_.Y}[!]{_.W} SQL-related error indicators detected")
            print(f"{_.Y}[E]{_.W} : {', '.join(findings)}")
            print(f"{_.B}[URL]{_.W} : {url}")

            report = Path.cwd() / "vuln.txt"

            with report.open("a", encoding="utf-8") as file:
                file.write(f"{url} | {', '.join(findings)}\n")

            print(f"Save To : {report}")
            print("\n")
            return True

        print(f"{_.R}[-]{_.W} No SQL error indicators detected.")
        print(f"{_.B}[URL]{_.W} : {url}")

        return False
