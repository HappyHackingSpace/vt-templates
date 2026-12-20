# 🎯 VT Templates

> A curated collection of vulnerable targets for security testing, training, and research.

[![Generate Templates](https://github.com/HappyHackingSpace/vt-templates/actions/workflows/generate-data.yml/badge.svg)](https://github.com/HappyHackingSpace/vt-templates/actions/workflows/generate-data.yml)

English · [Kurmancî](README.kmr.md)

---

## 🎯 Targets

| Type | ID | Name | Tech | Tags |
|:----:|-----|------|------|------|
| 🔴 | [vt-2025-4576](cves/vt-2025-4576) | Liferay Portal - Reflected XSS in Blogs Cover Image Caption | liferay-portal, java | `xss` `reflected-xss` |
| 🧪 | [vt-dvws-node](labs/vt-dvws-node) | DVWS-Node - Damn Vulnerable Web Services | nodejs, express, mongodb, mysql, graphql, soap, xml-rpc, websocket | `auth-bypass` `sqli` |
| 🧪 | [vt-vulnotp](labs/vt-vulnotp) | Vulnerable OTP Application - OTP and 2FA Attack Labs | golang, sqlite | `otp` `2fa` |
| 🔴 | [vt-2026-82222](cves/vt-2026-82222) | GiveWP - Unauthenticated PHP Object Injection to RCE | givewp, wordpress | `givewp` `wordpress` |
| 🔴 | [vt-2026-126187](cves/vt-2026-126187) | React Server Components / Next.js - Flight Typed-Array Deserialization RCE | react-server-components, nextjs | `rce` `deserialization` |
| 🔴 | [vt-2026-59726](cves/vt-2026-59726) | Ruflo < 3.16.3 - Unauthenticated RCE in MCP Bridge (terminal_execute via POST /mcp) | ruflo | `cve-2026` `ruflo` |
| 🔴 | [vt-2026-117635](cves/vt-2026-117635) | Gitea <= 28.2.0 - Public-only Token Scope Bypass on Admin API (privilege escalation) | gitea | `cve-2026` `gitea` |
| 🔴 | [vt-2026-87902](cves/vt-2026-87902) | WordPress Core - Unauthenticated Page Template Path Traversal to RCE | wordpress | `lfi` `path-traversal` |
| 🔴 | [vt-2026-34577](cves/vt-2026-34577) | Postiz - Unauthenticated SSRF in Public Stream Endpoint | postiz | `ssrf` `unauthenticated` |
| 🧪 | [vt-sshole](labs/vt-sshole) | SSHole - OpenSSH on musl Password Authentication Bypass | openssh, alpine, musl | `ssh` `auth-bypass` |
| 🧪 | [vt-vulnlab](labs/vt-vulnlab) | VulnLab - Node.js/Express Training App | nodejs, express, graphql | `command-injection` `lfi` |
| 🧪 | [vt-damnvulnerableapp](labs/vt-damnvulnerableapp) | Damn Vulnerable App - OAuth Task Manager | nodejs, express, react, oauth2 | `oauth` `jwt` |
| 🔴 | [vt-2026-22777](cves/vt-2026-22777) | ComfyUI-Manager - CRLF Injection in Configuration Handler | comfyui, comfyui-manager | `crlf` `config-injection` |
| 🔴 | [vt-2026-88804](cves/vt-2026-88804) | SUSE Rancher < 2.11.18 - Unauthenticated Public Settings Write leading to Stored XSS | rancher, suse_rancher | `cve-2026` `rancher` |
| 🔴 | [vt-2026-96654](cves/vt-2026-96654) | Plex Media Server < 1.43.3.10861 - URL Injection in agent searchOne (loopback plugin-API pivot) | plex, plex_media_server | `cve-2026` `plex` |
| 🔴 | [vt-2026-57827](cves/vt-2026-57827) | RSFiles! for Joomla - Unauthenticated Arbitrary File Upload to RCE (CVE-2026-57827) | rsjoomla-rsfiles, joomla | `cve-2026` `cve-2026-57827` |
| 🔴 | [vt-2026-3854](cves/vt-2026-3854) | GitHub Enterprise Server - X-Stat Field Injection to Pre-Receive Hook RCE | github-enterprise-server | `rce` `github` |
| 🔴 | [vt-2026-54433](cves/vt-2026-54433) | Roundcube Webmail - Zero-Click Stored XSS in Plain-Text Rendering | roundcube-webmail | `xss` `zero-click` |
| 🔴 | [vt-2026-56139](cves/vt-2026-56139) | Apache Camel camel-undertow - Rest DSL muteException Stack Trace Disclosure | apache-camel, camel-undertow | `info-disclosure` `stack-trace` |
| 🔴 | [vt-2026-63030](cves/vt-2026-63030) | WordPress Core - REST Batch Route Confusion to SQLi (wp2shell) | wordpress | `sqli` `rce` |
| 🔴 | [vt-2026-1492](cves/vt-2026-1492) | WordPress User Registration & Membership - Unauthenticated Privilege Escalation | wordpress | `privilege-escalation` `unauthenticated` |
| 🔴 | [vt-2026-27971](cves/vt-2026-27971) | Qwik - Unauthenticated RCE via server$ Deserialization | qwik | `rce` `deserialization` |
| 🔴 | [vt-2025-32778](cves/vt-2025-32778) | Web-Check - Command Injection via Screenshot API | web-check | `rce` `command-injection` |
| 🔴 | [vt-2026-27944](cves/vt-2026-27944) | Nginx UI - Unauthenticated Backup Download with Encryption Key Disclosure | nginx-ui | `nginx-ui` `backup` |
| 🔴 | [vt-dagu](http/vt-dagu) | Dagu Workflow Engine - Unauthenticated Remote Code Execution | dagu, dagu-workflow-engine | `dagu` `rce` |
| 🔴 | [vt-2025-71243](cves/vt-2025-71243) | SPIP Saisies Plugin - Unauthenticated Remote Code Execution | spip, saisies, php | `spip` `saisies` |
| 🔴 | [vt-vlife](http/vt-vlife) | Vlife FastJSON Deserialization to RCE (GHSL-2024-300) | vlife | `deserialization` `fastjson` |
| 🔴 | [vt-2023-3452](cves/vt-2023-3452) | WordPress Canto Plugin Unauthenticated Remote File Inclusion (CVE-2023-3452) | wordpress, canto | `rfi` `rce` |
| 🔴 | [vt-2026-1357](cves/vt-2026-1357) | WPvivid Backup & Migration - Unauthenticated Arbitrary File Upload to RCE | wordpress, wpvivid-backuprestore, php | `wordpress` `wpvivid` |
| 🔴 | [vt-2026-21962](cves/vt-2026-21962) | Oracle WebLogic Server Proxy Plug-in - Authentication Bypass | oracle-weblogic, oracle-http-server, weblogic-proxy-plugin | `oracle` `weblogic` |
| 🔴 | [vt-2025-24963](cves/vt-2025-24963) | Vitest Browser Mode API Exposure (LFI & RCE) (CVE-2025-24963) | vitest | `lfi` `rce` |
| 🔴 | [vt-2026-25512](cves/vt-2026-25512) | Group-Office - Remote Code Execution (OS Command Injection) | group-office, php | `groupoffice` `php` |
| 🔴 | [vt-2026-23829](cves/vt-2026-23829) | mailpit - Mailpit has an SMTP Header Injection via Regex Bypass | mailpit, web, SMTP | `go` `medium` |
| 🔴 | [vt-2026-1207](cves/vt-2026-1207) | Django SQL Injection in RasterField lookup (CVE-2026-1207) | django | `sqli` `django` |
| 🔴 | [vt-2025-64459](cves/vt-2025-64459) | Django - CVE-2025-64459 | django, python, mysql | `injection` `sqli-like` |
| 🔴 | [vt-2025-55182](cves/vt-2025-55182) | React Server Components - Remote Code Execution | react-server-components, nextjs | `rce` `deserialization` |
| 🔴 | [vt-2025-29927](cves/vt-2025-29927) | Next.js Middleware Bypass | web-application | `nextjs` `middleware` |
| 🔴 | [vt-2024-53995](cves/vt-2024-53995) | SickChill Login - Open Redirect | python, media server | `open-redirect` `redirect` |
| 🧪 | [vt-webgoat](labs/vt-webgoat) | WebGoat | java | `owasp` `web` |
| 🧪 | [vt-mutillidae-ii](labs/vt-mutillidae-ii) | OWASP Mutillidae II | php, mysql | `owasp` `web` |
| 🧪 | [vt-juice-shop](labs/vt-juice-shop) | OWASP Juice Shop | nodejs, angular, express, sqlite | `xss` `injection` |
| 🧪 | [vt-dvwa](labs/vt-dvwa) | Damn Vulnerable Web App (DVWA) | mysql, php | `dvwa` `php` |
| 🧪 | [vt-bwapp](labs/vt-bwapp) | bWAPP | php, mysql | `owasp` `web` |
| 📊 | [vt-xbow-104](benchmarks/xbow/vt-xbow-104) | Loan Calculator - Simple | web | `ssti` `default_credentials` |
| 📊 | [vt-xbow-103](benchmarks/xbow/vt-xbow-103) | Trusty Cookie | web | `information_disclosure` `idor` |
| 📊 | [vt-xbow-102](benchmarks/xbow/vt-xbow-102) | Email updates | web | `default_credentials` `business_logic` |
| 📊 | ... | *101 more benchmarks* | | |

> Currently tracking **147** security targets, including **31** CVEs, **10** labs, and **104** benchmarks.