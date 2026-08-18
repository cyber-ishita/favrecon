# FavRecon

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![CI](https://github.com/cyber-ishita/favrecon/actions/workflows/ci.yml/badge.svg)

**Favicon Hash Reconnaissance Tool** - Fetch favicons from target URLs, calculate their hashes (MMH3 & MD5), identify technologies, and generate search engine queries for Shodan, ZoomEye, FOFA, and Censys.

Inspired by [FavFreak](https://github.com/devanshbatham/FavFreak) and [FavUp](https://github.com/pielco11/fav-up), rebuilt with modern async Python, HTML-based favicon extraction, 100+ technology fingerprints, and multi-engine search query support.

## Features

- Fetch favicons from **both** `/favicon.ico` **and** HTML `<link rel="icon">` tags
- Calculate **MMH3** and **MD5** hashes
- **100+ built-in technology fingerprints** (Jenkins, Grafana, GitLab, Tomcat, etc.)
- Generate search queries for **Shodan, ZoomEye, FOFA, Censys**
- **Group domains** by matching favicon hash
- **Async bulk scanning** with configurable concurrency
- **Stdin pipe support** for integration with other tools
- **JSON output** for automation pipelines
- **Docker support**

## Installation

```bash
git clone https://github.com/cyber-ishita/favrecon.git
cd favrecon
pip install -r requirements.txt
pip install -e .
```

## Usage

### Single URL
```bash
favrecon -u https://example.com
```

### Bulk scan from file
```bash
favrecon -l urls.txt
```

### Pipe from stdin
```bash
cat urls.txt | favrecon
echo "https://example.com" | favrecon
```

### JSON output
```bash
favrecon -u https://example.com -j
favrecon -l urls.txt -j -o results.json
```

### Group by hash
```bash
favrecon -l urls.txt -g
```

### Custom concurrency
```bash
favrecon -l urls.txt -t 50
```

## Example Output

```
============================================================
  URL: https://jenkins.example.com
  MMH3 Hash: 81586312
  MD5 Hash:  a3b2c1d4e5f6...
  Technology: Jenkins

  Search Queries:
    shodan: http.favicon.hash:81586312
    zoomeye: iconhash:"81586312"
    fofa: icon_hash="81586312"
    censys: services.http.response.favicons.hashes: 81586312

  Shodan URL: https://www.shodan.io/search?query=http.favicon.hash%3A81586312
============================================================
```

## Docker

```bash
docker build -t favrecon .
docker run favrecon -u https://example.com
echo "https://example.com" | docker run -i favrecon
```

## How It Works

1. Takes a URL (or list of URLs) as input
2. Fetches the favicon by:
   - Parsing HTML for `<link rel="icon">` or `<link rel="shortcut icon">` tags
   - Falling back to `/favicon.ico` and `/favicon.png` default paths
3. Calculates MMH3 and MD5 hashes of the favicon bytes
4. Matches hashes against 100+ known technology fingerprints
5. Generates search engine queries for asset discovery

## Technology Fingerprints

FavRecon ships with 100+ built-in fingerprints covering:

| Category | Technologies |
|----------|-------------|
| Web Servers | Apache, Nginx, IIS, Tomcat |
| CMS | WordPress, Joomla, Drupal, Ghost |
| DevOps | Jenkins, GitLab, Gitea, Argo CD |
| Monitoring | Grafana, Prometheus, Kibana, Zabbix, Nagios |
| Security | Fortinet, Palo Alto, SonicWall, Cisco ASA, F5 |
| Databases | phpMyAdmin, Redis Commander, MongoDB Express |
| Panels | cPanel, Plesk, Webmin, Portainer |
| Virtualization | VMware vCenter, VMware ESXi, Proxmox |
| Collaboration | Jira, Confluence, Rocket.Chat, Mattermost |

Add your own fingerprints to `data/fingerprints.json`.

## Running Tests

```bash
pip install pytest pytest-asyncio
pytest tests/ -v
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/new-fingerprints`)
3. Add your changes and tests
4. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE) for details.

## Author

**Ishita Chhabra** - [GitHub](https://github.com/cyber-ishita) | [LinkedIn](https://linkedin.com/in/ishita-cyber)
