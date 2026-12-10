from enum import Enum
import os
from pathlib import Path

# constants about SOMEF configuration
# CONF_AUTHORIZATION = "Authorization"
CONF_GITHUB_AUTHORIZATION = "GitHubAuthorization"
CONF_GITLAB_AUTHORIZATION = "GitlabAuthorization"
CONF_CODEBERG_AUTHORIZATION = "CodebergAuthorization"
CONF_BITBUCKET_AUTHORIZATION = "BitbucketAuthorization"
# Backward-compatible key used in legacy code paths for GitHub authorization.
CONF_AUTHORIZATION = CONF_GITHUB_AUTHORIZATION
PROP_AUTHORIZATION = "Authorization"

CONF_DESCRIPTION = "description"
CONF_INVOCATION = "invocation"
CONF_INSTALLATION = "installation"
CONF_CITATION = "citation"
CONF_BASE_URI = "base_uri"
CONF_DEFAULT_BASE_URI = "https://w3id.org/okn/i/"
CONF_DOWNLOAD_LIMIT_MB = "download_limit_mb"

__DEFAULT_SOMEF_CONFIGURATION_FILE__ = "~/.somef/config.json"


# RDF vocabularies for ontology metadata extraction
DC_NAMESPACE = "http://purl.org/dc/elements/1.1/"
DCTERMS_NAMESPACE = "http://purl.org/dc/terms/"
VANN_NAMESPACE = "http://purl.org/vocab/vann/"
OWL_NAMESPACE = "http://www.w3.org/2002/07/owl#"
RDFS_NAMESPACE = "http://www.w3.org/2000/01/rdf-schema#"
SCHEMA_NAMESPACE = "http://schema.org/"
SKOS_NAMESPACE = "http://www.w3.org/2004/02/skos/core#"
PROV_NAMESPACE = "http://www.w3.org/ns/prov#"
PAV_NAMESPACE = "http://purl.org/pav/"
MOD_NAMESPACE = "http://www.isibang.ac.in/ns/mod#"
CC_NAMESPACE = "http://creativecommons.org/ns#"
FOAF_NAMESPACE = "http://xmlns.com/foaf/0.1/"

# constants with regular expressions. Right now this has room for becoming more efficient
REGEXP_BINDER = r'\[\!\[Binder\]([^\]]+)\]\(([^)]+)\)'
REGEXP_READTHEDOCS = r'http[s]?://[-a-zA-Z0-9+&@#/%?=~_|!:,.;]*[-a-zA-Z0-9+&@#/%=~_|]+.readthedocs.io/'
REGEXP_REDDIT = "(https://www.reddit.com/r/"
REGEXP_DISCORD = "(https://discord.com/invite/"
REGEXP_GITTER = "[![Gitter chat]"
REGEXP_SLACK = r"(https://(?:join\.slack\.com|[\w-]+\.slack\.com)/[^\s)\"'<>\]]+)"
# These are two of the most common ones for Python, but it may be expanded
REGEXP_PYPI = "[![PyPI]"
REGEXP_PYPI_2 = "[![Latest PyPI version]"
REGEXP_COLAB = "https://colab.research.google.com/drive"
# needed to cleanup bibtext files.
# REGEXP_BIBTEX = r'\@[a-zA-Z]+\{[.\n\S\s]+?[author|title][.\n\S\s]+?[author|title][.\n\S\s]+?\n\}'
# REGEXP_BIBTEX = r'@[a-zA-Z]+\{[\s\S]*?(?:author|title)[\s\S]*?(?:author|title)[\s\S]*?\}'
REGEXP_BIBTEX = r'@[a-zA-Z]+\{(?=[\s\S]*\bauthor\b)(?=[\s\S]*\btitle\b)[\s\S]*?\}'
REGEXP_DOI = r'\[\!\[DOI\]([^\]]+)\]\(([^)]+)\)'
REGEXP_LINKS = r"\[(.*?)?\]\(([^)]+)\)"
REGEXP_IMAGES = r"!\[(.*?)?\]\((.*?)?\)"
REGEXP_ISSN = r'issn\s*=\s*{([\d-]+)}'
REGEXP_YEAR = r'year\s*=\s*{(\d{4})}'
REGEXP_MONTH = r'month\s*=\s*{(\d{1,2})}'
REGEXP_PAGES = r'pages\s*=\s*{([\d-]+)}'

# Project Homepage badge'
REGEXP_PROJECT_HOMEPAGE = r'\[\!\[Project homepage\]([^\]]+)\]\(([^)]+)\)'

# Readthedocs badges'
REGEXP_READTHEDOCS_RST = (
    r"https?://readthedocs\.org/projects/[^\s/]+/badge/[^\s]*"
    r"[^\n]*?:target:\s*(https?://[^\s\"']+)"
)
REGEXP_READTHEDOCS_MD = (
    r"\(\s*(https?://[^\s\)]+\.readthedocs\.io[^\s\)]*)\s*\)"
)

REGEXP_READTHEDOCS_HTML = r"""
<a[^>]*href=['"](https?://[^'"]+)['"][^>]*>          # Capture href
(?:\s*|\n*)                                         # breaklines and optional spaces
<img[^>]*src=['"]https?://(?:readthedocs\.org/projects/|img\.shields\.io/pypi/)[^'"]+['"]  # Badge
"""

# For natural language citation
REGEXP_DOI_NATURAL = r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+'
REGEXP_YEAR_NATURAL = r'\b(19|20)\d{2}\b'
REGEXP_URL_NATURAL = r'https?://[^\s]+'
REGEXP_AUTHOR_NATURAL = r'^[A-Za-z\s,]+et al\.?'
REGEXP_TITLE_NATURAL = r'["“](.+?)["”]'

#License spdx
# REGEXP_APACHE = r'(?i)apache\s+license\s*,?\s*version\s*2\.0'
REGEXP_APACHE = r'(?i)apache(?:\s+license)?\s*(?:,?\s*version\s*)?2\.0'
REGEXP_GPL3 = r'(?i)gnu\s+general\s+public\s+license\s*,?\s*version\s*3(?:\.0)?'

# REGEXP_MIT = r'(?i)mit\s+license'
REGEXP_MIT = r'(?i)(mit\s+license|permission\s+is\s+hereby\s+granted|THE\s+SOFTWARE\s+IS\s+PROVIDED\s+"AS\s+IS")'
REGEXP_BSD2 = r'(?i)bsd\s*-?\s*2-?clause(?:\s*license)?'
REGEXP_BSD3 = r'(?i)bsd\s+3-clause\s+license'
REGEXP_BOOST = r'(?i)boost\s+software\s+license\s*,?\s*version\s*1\.0'
REGEXP_CC0 = r'(?i)creative\s+commons\s+zero\s+v?1\.0\s+universal'
REGEXP_EPL2 = r'(?i)eclipse\s+public\s+license\s*,?\s*version\s*2\.0'
REGEXP_AGPL3 = r'(?i)gnu\s+affero\s+general\s+public\s+license\s*(?:v(?:ersion)?\.?\s*3(?:\.0)?)'
REGEXP_GPL2 = r'(?i)gnu\s+general\s+public\s+license\s*,?\s*version\s*2(?:\.0)?'
REGEXP_LGPL1 = r'(?i)gnu\s+lesser\s+general\s+public\s+license\s*,?\s*version\s*1\.0'
REGEXP_MPL2 = r'(?i)mozilla\s+public\s+license\s*,?\s*version\s*2\.0'
REGEXP_UNLICENSE = r'(?i)the\s+unlicense'
REGEXP_CCBY4 = r'(?i)(creative\s+commons\s+attribution\s+4\.0(?:\s+international)?|cc[\s-]by[\s-]4\.0)'

# detect choosealicense in badges
REGEXP_CHOOSE_LICENSE = r'choosealicense\.com/licenses/([^/\s]+)'

# Detect organization in authors.md
# REGEXP_LTD_INC = r'\b(inc|ltd|llc|corporation)([.,]|\b)'
REGEXP_LTD_INC = r'\b(inc|ltd|llc|corporation|foundation|community|project|team|group|society|institute|association|consortium|organization|organisation)([.,]|\b)'

# Detect duplicate all kind of dois. 
REGEXP_ALL_DOIS = r'10\.\d{4,9}/[-._;()/:A-Z0-9]+'

# Detect zenodo latest doi in readme. 
ZENODO_API_BASE = "https://zenodo.org/api"
REGEXP_ZENODO_LATEST_DOI = r':target:\s*(https://zenodo\.org/badge/latestdoi/\d+)'
# REGEXP_ZENODO_DOI = r'https://zenodo\.org/badge/DOI/\d+'
REGEXP_ZENODO_DOI = r'https://zenodo\.org/badge/DOI/(10\.\d{4,9}/zenodo\.\d+)'
REGEXP_ZENODO_JSON_LD = r"<script[^>]*type=['\"]application/ld\+json['\"][^>]*>(.*?)</script>"

# Zenodo DOI as input accepts 10.5281/zenodo.X, https://doi.org/10.5281/zenodo.X
# and https://zenodo.org/records/X (or /record/X). Capture group = record id.
REGEXP_ZENODO_RECORD_ID = r'(?:10\.5281/zenodo\.|zenodo\.org/records?/)(\d+)'
REGEXP_ZENODO_REPOSITORY_PATTERN = (
    r'(https?://(?:github\.com|gitlab\.com|codeberg\.org|bitbucket\.org)/[^/\s]+/[^/\s#?]+)'
    r'(?:/(?:-/)?tree/([^/\s#?]+))?'
)
# Detect copyright information in license files. 
REGEXP_COPYRIGHT = r"copyright\s*(?:\(c\)|©|\(C\))?\s*\{?(\d{4}(?:-\d{4})?)\}?\s*\{?([^\n}]+)\}?"

REGEXP_CLEAN_HTML_TAGS = r'<[^>]+>'

# Features from readme
REGEXP_FEATURES = (
    r'(?im)^(?![ \t]*[-*+][ \t]+)[ \t]*.{0,80}?\b'
    r'(?:features?|highlights?|capabilit(?:y|ies)|functionalit(?:y|ies))\b'
    r'[^\n]{0,15}?:?[ \t]*\n'
    r'((?:[ \t]*[-*+][ \t]+.+\n?)+)'
)


# Docker detection 
REGEXP_DOCKER_CLI_CMD  = r'^\s*(?:\$\s*)?(?:sudo\s+)?(?P<cmd>docker\s+(?P<sub>run|pull|build)\b.*)$'
REGEXP_LINE_CONTINUATION = r'\\[ \t]*\r?\n'
REGEXP_DOCKER_CLI_IMAGE_REF = (
    r'^(?:[a-z0-9.-]+(?::\d+)?/)?'
    r'[a-z0-9]+(?:[._-][a-z0-9]+)*(?:/[a-z0-9]+(?:[._-][a-z0-9]+)*)*'
    r'(?::\w[\w.-]{0,127})?'
    r'(?:@sha256:[a-f0-9]{64})?$'
)
# Flags that consume the next token, per docker subcommand
DOCKER_FLAGS_WITH_VALUE = {
    "run": {
        "-v", "--volume", "-p", "--publish", "-e", "--env", "--env-file",
        "-w", "--workdir", "--name", "--network", "--net", "-u", "--user",
        "--entrypoint", "--mount", "-l", "--label", "--platform", "-h",
        "--hostname", "--cpus", "-m", "--memory", "--gpus", "--device",
        "--restart", "--add-host", "--cap-add", "--cap-drop", "--shm-size",
        "--ulimit", "--log-driver", "--pull", "-a", "--attach",
        "--runtime", "--ipc", "--pid", "--uts", "--userns", "--dns",
        "--link", "--volumes-from", "--tmpfs", "--expose", "--ip",
        "--group-add", "--security-opt", "--cpuset-cpus", "--memory-swap",
        "--pids-limit", "--sysctl", "--label-file", "--stop-signal",
    },
    "pull": {"--platform"},
    "build": {
        "-t", "--tag", "-f", "--file", "--build-arg", "--platform", "--target",
        "--label", "--network", "--cache-from", "--secret", "--ssh",
        "--progress", "-o", "--output",
        "--add-host", "--cache-to", "--iidfile", "-m", "--memory",
        "--shm-size", "--ulimit", "--cpuset-cpus",
    },
}
DOCKER_BUILD_TAG_FLAGS = ("-t", "--tag")

LICENSES_DICT = {
    "Apache License 2.0": {"regex": REGEXP_APACHE, "spdx_id": "Apache-2.0"},
    "GNU General Public License v3.0": {"regex": REGEXP_GPL3, "spdx_id": "GPL-3.0"},
    "MIT License": {"regex": REGEXP_MIT, "spdx_id": "MIT"},
    "BSD 2-Clause": {"regex": REGEXP_BSD2, "spdx_id": "BSD-2-Clause"},
    "BSD 3-Clause": {"regex": REGEXP_BSD3, "spdx_id": "BSD-3-Clause"},
    "Boost Software License 1.0": {"regex": REGEXP_BOOST, "spdx_id": "BSL-1.0"},
    "Creative Commons Zero v1.0": {"regex": REGEXP_CC0, "spdx_id": "CC0-1.0"},
    "Creative Commons Attribution 4.0 International": {"regex": REGEXP_CCBY4, "spdx_id": "CC-BY-4.0"},
    "Eclipse Public License 2.0": {"regex": REGEXP_EPL2, "spdx_id": "EPL-2.0"},
    "GNU Affero General Public License v3.0": {"regex": REGEXP_AGPL3, "spdx_id": "AGPL-3.0"},
    "GNU General Public License v2": {"regex": REGEXP_GPL2, "spdx_id": "GPL-2.0"},
    "GNU Lesser General Public License v1.0": {"regex": REGEXP_LGPL1, "spdx_id": "LGPL-1.0"},
    "Mozilla Public License 2.0": {"regex": REGEXP_MPL2, "spdx_id": "MPL-2.0"},
    "The Unlicense": {"regex": REGEXP_UNLICENSE, "spdx_id": "Unlicense"},
}
# Categories recognized by SOMEF (they all start by CAT_
CAT_ASSETS = "assets"
CAT_AUTHORS = "author"
CAT_APPLICATION_DOMAIN = "application_domain"
CAT_ACKNOWLEDGEMENT = "acknowledgement"
CAT_CITATION = "citation"
CAT_CONTRIBUTORS = "contributor"
CAT_CONTRIBUTING_GUIDELINES = "contributing_guidelines"
CAT_COC = "code_of_conduct"
CAT_CODE_REPOSITORY = "code_repository"
CAT_CONTACT = "contact"
CAT_CONTAINER = "container"
CAT_COPYRIGHT = "copyright_holder"
CAT_DATE_CREATED = "date_created"
CAT_DATE_UPDATED = "date_updated"
CAT_DATE_PUBLISHED = "date_published"
CAT_DESCRIPTION = "description"
CAT_DOCUMENTATION = "documentation"
CAT_DOWNLOAD = "download"
CAT_DOWNLOAD_URL = "download_url"
CAT_EXECUTABLE_EXAMPLE = "executable_example"
CAT_FAQ = "faq"
CAT_FEATURES = "features"
CAT_FORK_COUNTS = "forks_count"
CAT_FORKS_URLS = "forks_url"
CAT_FULL_NAME = "full_name"
CAT_FULL_TITLE = "full_title"
CAT_HOMEPAGE = "homepage"
CAT_HAS_BUILD_FILE = "has_build_file"
CAT_HAS_SCRIPT_FILE = "has_script_file"
CAT_IDENTIFIER = "identifier"
CAT_IMAGE = "images"
CAT_INSTALLATION = "installation"
CAT_INVOCATION = "invocation"
CAT_ISSUE_TRACKER = "issue_tracker"
CAT_KEYWORDS = "keywords"
CAT_LICENSE = "license"
CAT_LOGO = "logo"
CAT_MAINTAINER = "maintainer"
CAT_NAME = "name"
CAT_ONTOLOGIES = "ontologies"
CAT_OWNER = "owner"
CAT_PACKAGE_DISTRIBUTION = "package_distribution"
REGEXP_PACKAGE_MANAGER = r"""
    (?P<url>
        https?://
        (?:
            (?:pypi\.python\.org/pypi/[^/\s]+)|
            (?:anaconda\.org/[^/\s]+/[^/\s]+)|
            (?:search\.maven\.org/artifact/[^/\s]+/[^/\s]+(?:/[^/\s]+)?)
        )
    )
"""
CAT_PROGRAMMING_LANGUAGES = "programming_languages"
CAT_README_URL = "readme_url"
# CAT_REFERENCE_PUBLICATION = "reference_publication"
CAT_RELATED_DOCUMENTATION = "related_documentation"
CAT_RELATED_PAPERS = "related_papers"
CAT_RELEASES = "releases"
CAT_REQUIREMENTS = "requirements"
CAT_RUN = "run"
CAT_RUNTIME_PLATFORM = "runtime_platform"
CAT_STATUS = "repository_status"
CAT_STARS = "stargazers_count"
CAT_SUPPORT = "support"
CAT_SUPPORT_CHANNELS = "support_channels"
CAT_USAGE = "usage"
CAT_WORKFLOWS = "workflows"
CAT_APPLICATION_TYPE = "application_type"  # former CAT_TYPE
CAT_PACKAGE_ID = "package_id"
CAT_HAS_PACKAGE_FILE = "has_package_file"
CAT_VERSION = "version"
CAT_CONTINUOUS_INTEGRATION= "continuous_integration"
CAT_FUNDING = "funding"
CAT_DEV_STATUS = "development_status"
# Special category: missing categories
CAT_MISSING = "somef_missing_categories"
# list of those categories to be analyzed with supervised classification.
# supervised_categories = [CAT_DESCRIPTION, CAT_CITATION, CAT_INSTALLATION, CAT_INVOCATION]
# update jan 2025: only description is run, since the installation classifier is a bit noisy.
# we prioritize returning high precision, since some users get confused otherwise.
supervised_categories = [CAT_DESCRIPTION]

# list with all categories
all_categories = [CAT_APPLICATION_DOMAIN, CAT_ACKNOWLEDGEMENT, CAT_AUTHORS, CAT_CITATION, CAT_CONTAINER, CAT_CONTRIBUTORS,
                  CAT_CONTRIBUTING_GUIDELINES, CAT_CONTINUOUS_INTEGRATION,
                  CAT_COC, CAT_CODE_REPOSITORY, CAT_CONTACT, CAT_COPYRIGHT, CAT_DESCRIPTION, CAT_DATE_CREATED, CAT_DATE_UPDATED,
                  CAT_DOCUMENTATION, CAT_DOWNLOAD, CAT_DOWNLOAD_URL, CAT_EXECUTABLE_EXAMPLE,
                  CAT_FAQ, CAT_FORK_COUNTS, CAT_FORKS_URLS, CAT_FULL_NAME, CAT_FULL_TITLE, CAT_HAS_BUILD_FILE,
                  CAT_HAS_SCRIPT_FILE, CAT_IDENTIFIER, CAT_IMAGE, CAT_INSTALLATION, CAT_FEATURES,
                  CAT_INVOCATION, CAT_ISSUE_TRACKER,CAT_HOMEPAGE, CAT_KEYWORDS, CAT_LICENSE, CAT_LOGO, CAT_NAME, CAT_ONTOLOGIES,
                  CAT_OWNER, CAT_PACKAGE_DISTRIBUTION, CAT_HAS_PACKAGE_FILE, CAT_PROGRAMMING_LANGUAGES, CAT_README_URL,
                  CAT_RELATED_DOCUMENTATION, CAT_RELEASES, CAT_RUN, CAT_RUNTIME_PLATFORM, CAT_RELATED_PAPERS,
                  CAT_STATUS, CAT_REQUIREMENTS, CAT_STARS, CAT_SUPPORT, CAT_SUPPORT_CHANNELS, CAT_USAGE,
                  CAT_WORKFLOWS, CAT_APPLICATION_TYPE]

# All properties used by SOMEF to label the output JSON
# Provenance:
PROP_PROVENANCE = "somef_provenance"
PROP_SOMEF_VERSION = "somef_version"
PROP_SOMEF_SCHEMA_VERSION = "somef_schema_version"
PROP_DATE = "date"
# for Category:
PROP_CONFIDENCE = "confidence"
PROP_RESULT = "result"
PROP_SOURCE = "source"
PROP_TECHNIQUE = "technique"
# for Result:
PROP_FORMAT = "format"
PROP_TYPE = "type"
AGENT_TYPE = "agent_type"  # Special type needed when objects are nested
PROP_VALUE = "value"
# For Result types
PROP_AUTHOR = "author"
PROP_AUTHOR_NAME = "name"
PROP_AFFILIATION = "affiliation"
PROP_BROWSER_URL = "browser_download_url"
PROP_CONTENT_TYPE = "content_type"
PROP_DOI = "doi"
PROP_DESCRIPTION = "description"
PROP_DATE_CREATED = "date_created"
PROP_DATE_CREATED_AT = "created_at"
PROP_DATE_PUBLISHED = "date_published"
PROP_DATE_UPDATED = "date_updated"
PROP_DEPENDENCY_TYPE = "dependency_type"
PROP_DEPENDENCY_RESOLVER = "dependency_resolver"
PROP_DOCUMENTATION = "documentation"
PROP_EMAIL = "email"
PROP_GIVEN_NAME = "given_name"
PROP_FAMILY_NAME = "family_name"
PROP_FUNDER = "funder"
PROP_FUNDING = "funding"
PROP_HTML_URL = "html_url"
PROP_IDENTIFIER = "identifier"
PROP_JOURNAL = "journal"
PROP_LAST_NAME = "last_name"
PROP_LICENSE = "license"
PROP_NAME = "name"
PROP_ORIGINAL_HEADER = "original_header"
PROP_PAGES = "pages"
PROP_PARENT_HEADER = "parent_header"
PROP_PREFERRED_CITATION = "is_preferred_citation"
PROP_PREFERRED_NS_PREFIX = "preferred_namespace_prefix"
PROP_PREFERRED_NS_URI = "preferred_namespace_uri"
PROP_RELEASE_ID = "release_id"
PROP_ROLE = "role"
PROP_SIZE = "size"
PROP_SPDX_ID = "spdx_id"
PROP_TAG = "tag"
PROP_COMMIT = "commit"
PROP_URI = "uri"
PROP_URL = "url"
PROP_USERNAME = "username"
PROP_VERSION = "version"
PROP_YEAR = "year"
PROP_ZIPBALL_URL = "zipball_url"
PROP_TARBALL_URL = "tarball_url"
# Publications
PROP_TITLE = "title"
# Assets from releases
# PROP_ASSETS = "assets"
PROP_CONTENT_URL = "content_url"
PROP_ENCODING_FORMAT = "encoding_format"
PROP_UPLOAD_DATE = "upload_date"
PROP_CONTENT_SIZE = "content_size"
PROP_DOWNLOAD_COUNT = "download_count"

PROP_IMAGE = "image"
PROP_EXECUTION_COMMAND = "execution_command"
PROP_BUILD_COMMAND = "build_command"

# Format:
FORMAT_BIB = "bibtex"
FORMAT_CFF = "cff"
FORMAT_JUPYTER_NB = "jupyter_notebook"
FORMAT_DOCKERFILE = "dockerfile"
FORMAT_DOCKER_COMPOSE = "docker_compose"
FORMAT_READTHEDOCS = "readthedocs"
FORMAT_WIKI = "wiki"
# Package types
FORMAT_PYTHON_SETUP_PY = "setup.py"
FORMAT_POM_XML = "pom.xml"
FORMAT_PYPROJECT_TOML = "pyproject.toml"
FORMAT_PACKAGE_JSON = "package.json"


# Result types: data types
STRING = "String"
URL = "Url"
DATE = "Date"
NUMBER = "Number"
TEXT_EXCERPT = "Text_excerpt"
FILE_DUMP = "File_dump"

# Result types: entities (complex objects)
AGENT = "Agent"
RELEASE = "Release"
LICENSE = "License"
ONTOLOGY = "Ontology"
# PUBLICATION = "Publication"
LANGUAGE = "Programming_language"
SOFTWARE_APPLICATION = "SoftwareApplication"
SOFTWARE_DEPENDENCY = "SoftwareDependency"
SCHOLARLY_ARTICLE = "ScholarlyArticle"

# Different techniques
TECHNIQUE_SUPERVISED_CLASSIFICATION = "supervised_classification"
TECHNIQUE_HEADER_ANALYSIS = "header_analysis"
TECHNIQUE_REGULAR_EXPRESSION = "regular_expression"
TECHNIQUE_FILE_EXPLORATION = "file_exploration"
TECHNIQUE_CODE_CONFIG_PARSER = "code_parser"
TECHNIQUE_GITHUB_API = "GitHub_API"
TECHNIQUE_GITLAB_API = "GitLab_API"
TECHNIQUE_CODEBERG_API = "Codeberg_API"
TECHNIQUE_BITBUCKET_API = "Bitbucket_API"
TECHNIQUE_ZENODO_API = "Zenodo_API"
TECHNIQUE_HEURISTICS = "software_type_heuristics"

# GitHub properties
GITHUB_DOMAIN = "github.com"
GITHUB_ACCEPT_HEADER = "application/vnd.github.v3+json"
GITHUB_API = "https://api.github.com/repos"

#Codeberg properties
CODEBERG_DOMAIN = "codeberg.org"
CODEBERG_API = "https://codeberg.org/api/v1/repos"

# Bitbucket properties
BITBUCKET_DOMAIN = "bitbucket.org"
BITBUCKET_API = "https://api.bitbucket.org/2.0/repositories"

# Software Heritage
SWH_ROOT = "https://archive.softwareheritage.org/"
ZENODO_DOI_ROOT = "https://doi.org/10.5281/zenodo."
ZENODO_RECORD_ROOT = "https://zenodo.org/records/"
REGEXP_SWH = r'\[\!\[SWH\]([^\]]+)\]\(([^)]+)\)'
REGEXP_SWH_ANCHOR = r"anchor=(swh:1:[a-z]+:[a-f0-9]{40})"
REGEXP_SWH_ALL_IDENTIFIERS = r"(swh:1:[a-z]+:[a-f0-9]{40})"
# Spdx url
SPDX_BASE = "https://spdx.org/licenses/"

# Codeowners file
CODEOWNERS_FILE = "CODEOWNERS"

# Crosswalk to retrieve easily contents of interest from the GitHub response
github_crosswalk_table = {
    CAT_CODE_REPOSITORY: "html_url",
    "languages_url": "languages_url",
    CAT_OWNER: ["owner", "login"],
    AGENT_TYPE: ["owner", "type"],  # used to determine if owner is User or Organization
    CAT_DATE_CREATED: "created_at",
    CAT_DATE_UPDATED: "updated_at",
    CAT_LICENSE: "license",
    CAT_DESCRIPTION: "description",
    CAT_NAME: "name",
    CAT_FULL_NAME: "full_name",
    CAT_ISSUE_TRACKER: "issues_url",
    CAT_FORKS_URLS: "forks_url",
    CAT_STARS: "stargazers_count",
    CAT_KEYWORDS: "topics",
    CAT_FORK_COUNTS: "forks_count",
    CAT_HOMEPAGE: "homepage"
}

# Crosswalk to retrieve easily contents of interest from the codeberg response
codeberg_crosswalk_table = {
    CAT_CODE_REPOSITORY: "html_url",
    "languages_url": "languages_url",
    CAT_OWNER: ["owner", "login"],
    # AGENT_TYPE: ["owner", "type"],
    CAT_DATE_CREATED: "created_at",
    CAT_DATE_UPDATED: "updated_at",
    CAT_DESCRIPTION: "description",
    CAT_NAME: "name",
    CAT_FULL_NAME: "full_name",
    # CAT_ISSUE_TRACKER: "issues_url",
    CAT_STARS: "stars_count",              
    CAT_KEYWORDS: "topics",
    CAT_FORK_COUNTS: "forks_count",
    CAT_HOMEPAGE: "website"
}


bitbucket_crosswalk_table = {
    CAT_FULL_NAME: "full_name",
    CAT_NAME: "name",
    CAT_DESCRIPTION: "description",
    CAT_DATE_CREATED: "created_on",
    CAT_DATE_UPDATED: "updated_on",
    CAT_OWNER: ["owner", "username"],
    CAT_CODE_REPOSITORY: ["links", "html", "href"],
    CAT_HOMEPAGE: "website",
    CAT_FORKS_URLS: ["links", "forks", "href"]
    # CAT_PROGRAMMING_LANGUAGES: "language",
}

# Mapping for releases
release_crosswalk_table = {
    PROP_TAG: 'tag_name',
    PROP_NAME: 'name',
    PROP_AUTHOR: ['author', 'login'],
    AGENT_TYPE: ['author', 'type'],
    PROP_DESCRIPTION: 'body',
    PROP_TARBALL_URL: 'tarball_url',
    PROP_ZIPBALL_URL: 'zipball_url',
    PROP_HTML_URL: 'html_url',
    PROP_URL: 'url',
    PROP_RELEASE_ID: 'id',
    PROP_DATE_CREATED: 'created_at',
    PROP_DATE_PUBLISHED: "published_at",
    CAT_ASSETS: "assets"
}

release_gitlab_crosswalk_table = {
    PROP_TAG: 'tag_name',
    PROP_NAME: 'name',
    PROP_AUTHOR: ['author', 'username'],
    PROP_DESCRIPTION: 'description',
    PROP_TARBALL_URL: ['assets', 'sources'],
    PROP_ZIPBALL_URL: ['assets', 'sources'],
    PROP_HTML_URL: ['_links', 'self'],
    PROP_URL: ['_links', 'self'],
    PROP_RELEASE_ID: 'tag_name',
    PROP_DATE_CREATED: 'created_at',
    PROP_DATE_PUBLISHED: "released_at",
    CAT_ASSETS: "assets"
}

release_assets_github = {
    PROP_URL: "url",
    PROP_NAME: "name",
    PROP_SIZE: "size",
    PROP_BROWSER_URL: "browser_download_url",
    PROP_CONTENT_TYPE: "content_type",
    PROP_DATE_CREATED_AT: "created_at",
    PROP_DOWNLOAD_COUNT: "download_count"
}

release_assets_codeberg = {
    PROP_URL: "url",
    PROP_NAME: "name",
    PROP_SIZE: "size",
    PROP_BROWSER_URL: "browser_download_url",
    PROP_CONTENT_TYPE: "content_type",
    PROP_DATE_CREATED_AT: "created_at",
    PROP_DOWNLOAD_COUNT: "download_count"
}

release_codeberg_crosswalk_table = {
    PROP_TAG: 'tag_name',
    PROP_NAME: 'name',
    PROP_AUTHOR: ['author', 'login'],
    # AGENT_TYPE: ['author', 'type'],
    PROP_DESCRIPTION: 'body',
    PROP_TARBALL_URL: 'tarball_url',
    PROP_ZIPBALL_URL: 'zipball_url',
    PROP_HTML_URL: 'html_url',
    PROP_URL: 'url',
    PROP_RELEASE_ID: 'id',
    PROP_DATE_CREATED: 'created_at',
    PROP_DATE_PUBLISHED: "published_at",
    # CAT_ASSETS: "attachments"               
}

release_bitbucket_crosswalk_table = {
    PROP_TAG: "name",
    PROP_NAME: "name",
}
# Minimum percentage of total bytes a programming language must have to be considered relevant in CodeMeta file.
MINIMUM_PERCENTAGE_LANGUAGE_PROGRAMMING = 10

# TO DO: Assess run and download.
categories_files_header = [CAT_INSTALLATION, CAT_CITATION, CAT_ACKNOWLEDGEMENT, "run", "download", CAT_REQUIREMENTS,
                           CAT_CONTACT, CAT_DESCRIPTION, CAT_CONTRIBUTORS, CAT_DOCUMENTATION, CAT_LICENSE, CAT_USAGE,
                           CAT_FAQ, CAT_SUPPORT, CAT_IDENTIFIER, CAT_HAS_BUILD_FILE, CAT_EXECUTABLE_EXAMPLE, CAT_KEYWORDS, CAT_RUNTIME_PLATFORM]

# Config to materialize with yarrrml.yml.
MAPPING_CONFIG = """
                    [DataSource1]
                    mappings: $PATH
                    file_path: $DATA
                 """
                 
# Config to materialize with rml.ttl.
MAPPING_CONFIG_DICT = """
                    [DataSource1]
                    mappings: $PATH
                 """
       
# YML by default          
# mapping_path = str(Path(__file__).parent.parent) + os.path.sep + "mapping" + os.path.sep + "yarrrml.yml"
 
mapping_path = str(Path(__file__).parent.parent) + os.path.sep + "mapping" + os.path.sep + "rml.ttl"

AUX_RELEASES_IDS = "releases_ids"

class RepositoryType(Enum):
    GITHUB = 1
    GITLAB = 2
    LOCAL = 3
    CODEBERG = 4
    BITBUCKET = 5

# Media/script/non-software sets
workflow_extensions=('.ga','.cwl','.nf','.knwf','.t2flow','.dag','.kar','.wdl',".smk",".snake")
code_extensions = (".jl",".sql",".ddl",".psql",".mysql",".oracle",".plsql",".py",".java",".jar",".bash",".sh",".cs",".dll",".cpp",".c",".php",".phtml",".ps1",".rs",".go",".kt",".rb",".pl",".lua",".dart",".groovy",".asm",".swift",".R",".r")
ontology_extensions=(".rdf",".ttl",".owl",".nt",".owl2",".nq",".n3",".rdfs") 
media_files=(".mp4",".mp3",".wav",".bmp",".gif",".png",".jpeg",".jpg",".svg",".webp",".xls",".xlsx",".ico",".webm",".wmv",".txt")

# Folders ignored in process_files.py/process_repository_files
IGNORED_DIRS = {"test", "tests", "node_modules", "venv", "__pycache__"}

SIZE_DOWNLOAD_LIMIT_MB = 200
DOWNLOAD_TIMEOUT_SECONDS = 120
RATE_LIMIT_MAX_RETRIES = 4
RATE_LIMIT_MAX_WAIT_SECONDS = 60
RATE_LIMIT_DEFAULT_WAIT_SECONDS = 5

# CODEMETA Categories. All start with CAT_CODEMETA
CAT_CODEMETA_ALTERNATENAME = "alternateName"
CAT_CODEMETA_APPLICATIONCATEGORY = "applicationCategory"
CAT_CODEMETA_ARCHIVEDAT = "archivedAt"
CAT_CODEMETA_AUTHOR = "author"
CAT_CODEMETA_BUILDINSTRUCTIONS = "buildInstructions"
CAT_CODEMETA_CITEASID = "citeAsID"
CAT_CODEMETA_CITEWITH = "citeWith"  
CAT_CODEMETA_CODEREPOSITORY = "codeRepository"
CAT_CODEMETA_CONTRIBUTOR = "contributor"
CAT_CODEMETA_CONTINUOUSINTEGRATION = "continuousIntegration"
CAT_CODEMETA_COPYRIGHTHOLDER = "copyrightHolder"
CAT_CODEMETA_COPYRIGHTYEAR = "copyrightYear"
CAT_CODEMETA_CREDITTEXT = "creditText"
CAT_CODEMETA_DATECREATED = "dateCreated"
CAT_CODEMETA_DATEMODIFIED = "dateModified"
CAT_CODEMETA_DATEPUBLISHED = "datePublished"
CAT_CODEMETA_DESCRIPTION = "description"
CAT_CODEMETA_DEVELOPMENTSTATUS = "developmentStatus"
CAT_CODEMETA_DOWNLOADURL = "downloadUrl"
CAT_CODEMETA_FEATURELIST = "featureList"
CAT_CODEMETA_FUNDER = "funder"
CAT_CODEMETA_FUNDING = "funding"
CAT_CODEMETA_ISSUETRACKER = "issueTracker"
CAT_CODEMETA_IDENTIFIER = "identifier"
CAT_CODEMETA_KEYWORDS = "keywords"
CAT_CODEMETA_LICENSE = "license"
CAT_CODEMETA_LOGO = "logo"
CAT_CODEMETA_MAINTAINER = "maintainer"
CAT_CODEMETA_NAME = "name"
CAT_CODEMETA_OWNER = "schema:owner"
CAT_CODEMETA_PROGRAMMINGLANGUAGE = "programmingLanguage"
CAT_CODEMETA_README = "readme"
CAT_CODEMETA_REFERENCEPUBLICATION = "referencePublication"
CAT_CODEMETA_RELEASENOTES = "releaseNotes"
CAT_CODEMETA_RUNTIMEPLATFORM = "runtimePlatform"
CAT_CODEMETA_SOFTWAREREQUIREMENTS = "softwareRequirements"
CAT_CODEMETA_SOFTWAREVERSION = "softwareVersion"
CAT_CODEMETA_URL = "url"

PROP_CODEMETA_GIVENAME = "givenName"
PROP_CODEMETA_FAMILYNAME = "familyName"
PROP_CODEMETA_ID= "@id"
PROP_CODEMETA_TYPE = "@type"
TYPE_CONTRIBUTOR_ORGANIZATION = "Organization"
TYPE_CONTRIBUTOR_PERSON = "Person"

TYPE_GRANT = "Grant"
TYPE_ORGANIZATION = "Organization"
# DOCKER labels maintainer
# REGEXP_MAINTAINER_LABEL_OCI = r'^\s*LABEL\s+org\.opencontainers\.image\.authors\s*=\s*["\']?(.+?)["\']?\s*$'
REGEXP_MAINTAINER_LABEL_OCI = r'^\s*LABEL\s+org\.opencontainers\.image\.authors\s*=\s*["\']([^"\'\\]+)["\']?\s*(?:\\)?\s*$'
REGEXP_MAINTAINER_LABEL_FREE = r'^\s*LABEL\s+"?maintainer"?\s*=\s*["\']?(.+?)["\']?\s*$'
REGEXP_MAINTAINER = r'^\s*MAINTAINER\s+(.+)$'
REGEXP_DOCKER_TITLE = r'org\.opencontainers\.image\.title\s*=\s*"([^"]+)"'
REGEXP_DOCKER_DESCRIPTION = r'org\.opencontainers\.image\.description\s*=\s*"([^"]+)"'
REGEXP_DOCKER_LICENSES = r'org\.opencontainers\.image\.licenses\s*=\s*"([^"]+)"'
REGEXP_DOCKER_SOURCE   = r'org\.opencontainers\.image\.source\s*=\s*"([^"]+)"'
REGEXP_DOCKER_URL      = r'org\.opencontainers\.image\.url\s*=\s*"([^"]+)"'
REGEXP_DOCKER_VERSION = r'org\.opencontainers\.image\.version\s*=\s*"([^"]+)"'
REGEXP_DOCKER_DOCUMENTATION = r'org\.opencontainers\.image\.documentation\s*=\s*"([^"]+)"'
REGEXP_DOCKER_VENDOR = r'org\.opencontainers\.image\.vendor\s*=\s*"([^"]+)"'
REGEXP_DOCKER_CREATED_DATE = r'org\.opencontainers\.image\.created\s*=\s*"([^"]+)"'

# Schema.org properties accepted by Google for software metadata.
# Any property not in this set will be prefixed as codemeta.
# Just for -gc or --google_codemeta_out flag
SCHEMA_ORG_PROPERTIES = { 
    "@type", 
    "name", 
    "description", 
    "author", 
    "keywords",
    "license",
    "url",
    "identifier",
    "programmingLanguage",
    "releaseNotes",
    "releaseDate"
    }

# Filenames considered by SOMEF as structured dependency sources.
STRUCTURED_REQUIREMENTS_SOURCES = [
    "pom.xml", 
    "requirements.txt", 
    "setup.py", 
    "environment.yml", 
    "pyproject.toml"
    ]

# Schema.org software types used to classify requirement entries.
# used in nex mapping
SCHEMA_SOFTWARE_APPLICATION = "SoftwareApplication"
SCHEMA_SOFTWARE_SOURCE_CODE = "SoftwareSourceCode"
SCHEMA_SOFTWARE_SYSTEM = "SoftwareSystem"

REQUIREMENT_ENTRIES_TYPE_MAP = {
    "application": SCHEMA_SOFTWARE_APPLICATION,
    "source": SCHEMA_SOFTWARE_SOURCE_CODE,
    "system": SCHEMA_SOFTWARE_SYSTEM,
}

# Properties from codeowners file.
PROP_CODEOWNERS_NAME = "name"
PROP_CODEOWNERS_COMPANY = "company"
PROP_CODEOWNERS_EMAIL = "email"

NEGATIVE_PATTERNS_CITATION_HEADERS = [
    "reference implementation",
    "reference architecture",
    "reference model",
    "reference design",
    "node references",
]

DEPENDENCY_TYPE_RUNTIME = "runtime"
DEPENDENCY_TYPE_DEVELOPMENT = "development"

# same length for all categories or different length depending on the category????????.
# This is used in the header analysis technique, to determine how many words from the header should be included in the analysis
# and avoid including false positives.
MAX_HEADER_WORDS = {
    CAT_DOCUMENTATION: 5,
    CAT_REQUIREMENTS: 3,
    CAT_CITATION: 5,
}

# Confidence thresholds for header analysis based on header length
HEADER_CONFIDENCE_THRESHOLDS = [
    (3, 1.0),   # 1-3 words -> confidence 1.0
    (6, 0.8),   # 4-6 words -> confidence 0.8
    (10, 0.5),  # 7-10 words -> confidence 0.5
    (11, 0.1),  # 11+ words -> confidence 0.1
]
# in case not exist in config file. But config file has higher priority than this default value.
CONF_SIMILARITY_THRESHOLD = "similarity_threshold"
CONF_DEFAULT_SIMILARITY_THRESHOLD = 0.8

# Keywords for OS/platform header detection (terms WordNet cannot handle semantically)
OS_PLATFORM_HEADER_KEYWORDS = [
    "windows", "linux", "macos", "mac os", "osx", "os x", "unix",
    "ubuntu", "debian", "centos", "fedora", "red hat",
    "platform", "platforms", "operating system", "os",
    "docker", "container", "conda", "anaconda", "miniconda",
    "compatibility", "system requirements", "supported os",
    "supported platforms", "tested on", "runs on", "environment",
]

INSTALLATION_HEADER_KEYWORDS = [
    "importing",
    "downloading",
    "download",
    "as a dependency",
    "as dependency",
    "via pip",
    "via conda",
    "via npm",
    "via maven",
    "getting started",
    "quick start",
    "quickstart",
]
# Regular expressions for OS/platform detection in header analysis
REGEXP_OS_WINDOWS = r'(?i)\bwindows\s*(\d[\d.]*\d|\d+)?'
REGEXP_OS_MACOS = r'(?i)(?:\bmacos|\bmac\s*os|\bos\s*x|\bosx)\s*(\d+(?:\.\d+)*)?'
REGEXP_OS_UBUNTU = r'(?i)\bubuntu\s*(\d+(?:\.\d+)*)?'
REGEXP_OS_DEBIAN = r'(?i)\bdebian\s*(\d+(?:\.\d+)*)?'
REGEXP_OS_CENTOS = r'(?i)\bcentos\s*(\d+(?:\.\d+)*)?'
REGEXP_OS_FEDORA = r'(?i)\bfedora\s*(\d+(?:\.\d+)*)?'
REGEXP_OS_REDHAT = r'(?i)\bred\s*hat\b'
REGEXP_OS_LINUX = r'(?i)\blinux\b'
REGEXP_OS_UNIX = r'(?i)\bunix\b'
REGEXP_OS_DOCKER = r'(?i)\bdocker\b'
REGEXP_OS_CONDA = r'(?i)\bconda\b|\banaconda\b|\bminiconda\b'

# Mapping of OS/platform patterns to their normalized names
OS_PATTERNS = [
    (REGEXP_OS_WINDOWS, "Windows"),
    (REGEXP_OS_MACOS, "macOS"),
    (REGEXP_OS_UBUNTU, "Ubuntu"),
    (REGEXP_OS_DEBIAN, "Debian"),
    (REGEXP_OS_CENTOS, "CentOS"),
    (REGEXP_OS_FEDORA, "Fedora"),
    (REGEXP_OS_REDHAT, "Red Hat"),
    (REGEXP_OS_LINUX, "Linux"),
    (REGEXP_OS_UNIX, "Unix"),
    (REGEXP_OS_DOCKER, "Docker"),
    (REGEXP_OS_CONDA, "Conda")
]

OS_EXTRACTION_CATEGORIES = {
    CAT_RUNTIME_PLATFORM,
    CAT_REQUIREMENTS,
    CAT_INSTALLATION
}

# Enrichment 
OPENALEX_BASE = "https://api.openalex.org"
OPENAIRE_BASE = "https://api.openaire.eu/graph/v4"
OPENAIRE_EXPLORE = "https://explore.openaire.eu"
OPENAIRE_NAMESPACE = "http://namespace.openaire.eu/oaf"
REGEXP_DOI_IN_URL = r'(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)'
REGEXP_FIND_ZENODO = r'zenodo\.(\d+)'
PROP_OPENALEX_ID = "openalex_id"
PROP_OPENAIRE_ID = "openaire_id"
PROP_SWHID = "swhid"
PROP_PROJECT_CODE = "project_code"
PROP_PROJECT_TITLE = "project_title"
PROP_PROJECT_ACRONYM = "project_acronym"
PROP_GRANT_ID = "grant_id"
PROP_FUNDER = "funder"
PROP_START_DATE = "start_date"
PROP_END_DATE = "end_date"

# Funding badges regex to detect funding links in README
REGEXP_FUNDING_BADGES = (
    r'https?://(?:www\.)?(?:'
    r'github\.com/sponsors/|'
    r'opencollective\.com/|'
    r'patreon\.com/|'
    r'ko-fi\.com/|'
    r'liberapay\.com/|'
    r'buymeacoffee\.com/|'
    r'paypal\.me/|'
    r'paypal\.com/donate'
    r')[^\s()\[\]{}<>"\']+'
)

FUNDING_PLATFORM_NAMES = {
    "github.com/sponsors": "GitHub Sponsors",
    "opencollective.com": "Open Collective",
    "patreon.com": "Patreon",
    "ko-fi.com": "Ko-fi",
    "buymeacoffee.com": "Buy Me a Coffee",
    "liberapay.com": "Liberapay",
    "paypal.me": "PayPal",
    "paypal.com/donate": "PayPal",
}

FEATURES_HEADER_KEYWORDS = [
    "features", "core features", "main features", "key features",
    "highlights", "capabilities", "functionalities", "functionality",
]

# Dcitionary used by rapidfuzz when a header token has no synsets (ej typo: "Instalation" = CAT_INSTALLATION).
# Same keywords as the wordnet and synsets in header_analysis.

HEADER_VOCABULARY = {
    # citation
    "citation": CAT_CITATION, "citations": CAT_CITATION,
    "reference": CAT_CITATION, "references": CAT_CITATION,
    # acknowledgement
    "acknowledgement": CAT_ACKNOWLEDGEMENT, "acknowledgements": CAT_ACKNOWLEDGEMENT,
    "acknowledgment": CAT_ACKNOWLEDGEMENT, "acknowledgments": CAT_ACKNOWLEDGEMENT,
    # run
    "execute": CAT_RUN,
    # installation
    "installation": CAT_INSTALLATION, "install": CAT_INSTALLATION,
    "setup": CAT_INSTALLATION, "preparation": CAT_INSTALLATION,
    "prepare": CAT_INSTALLATION, "manual": CAT_INSTALLATION,
    "guide": CAT_INSTALLATION,
    # download
    "download": CAT_DOWNLOAD,
    # requirements
    "requirement": CAT_REQUIREMENTS, "requirements": CAT_REQUIREMENTS,
    "prerequisite": CAT_REQUIREMENTS, "prerequisites": CAT_REQUIREMENTS,
    "dependency": CAT_REQUIREMENTS, "dependencies": CAT_REQUIREMENTS,
    # contact
    "contact": CAT_CONTACT,
    # description
    "description": CAT_DESCRIPTION, "introduction": CAT_DESCRIPTION,
    "basics": CAT_DESCRIPTION, "summary": CAT_DESCRIPTION,
    # contributors / contributing
    "contributor": CAT_CONTRIBUTORS, "contributors": CAT_CONTRIBUTORS,
    "contributing": CAT_CONTRIBUTING_GUIDELINES,
    # documentation
    "documentation": CAT_DOCUMENTATION,
    # license
    "license": CAT_LICENSE, "licence": CAT_LICENSE,
    # usage
    "usage": CAT_USAGE, "example": CAT_USAGE, "examples": CAT_USAGE,
    "tutorial": CAT_USAGE, "tutorials": CAT_USAGE, "started": CAT_USAGE,
    # faq
    "errors": CAT_FAQ, "problems": CAT_FAQ,
    # features
    "feature": CAT_FEATURES, "features": CAT_FEATURES,
    # support
    "support": CAT_SUPPORT, "report": CAT_SUPPORT,
    # funding
    "funding": CAT_FUNDING,
}

# provider DOI
DATACITE_API_BASE = "https://api.datacite.org"
PROP_PROVIDER = "provider"
SWH_PROVIDER_NAME = "Software Heritage"
