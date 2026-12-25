"""Connection profiles available from the default repository.

Downloads the repository index when building the site and exposes the profiles
grouped by provider to templates as `PROFILES`, with the total number of
profiles as `PROFILES_COUNT`. The build continues without the list when the
index is not available.
"""
import json
import logging
import urllib.request
from urllib.parse import quote

from pelican import signals

log = logging.getLogger(__name__)

REPOSITORY = 'https://profiles.cyberduck.io/'
EXTENSION = '.cyberduckprofile'
TIMEOUT = 30

PROTOCOLS = {
    'azure': 'Azure',
    'davs': 'WebDAV',
    'dracoon': 'DRACOON',
    'ftp': 'FTP',
    'ftps': 'FTP-SSL',
    'gs': 'Google Storage',
    'onedrive': 'OneDrive',
    'owncloud': 'ownCloud',
    's3': 'S3',
    'sftp': 'SFTP',
    'sharepoint': 'SharePoint',
    'sharepoint-site': 'SharePoint',
    'smb': 'SMB',
    'spectra': 'Spectra S3',
    'swift': 'OpenStack Swift',
}

# Filename prefixes and the provider to list the profile under. First match wins. Other profiles are
# grouped by filename without the parenthesized suffix, e.g. `Wasabi (us-east-1)`.
PROVIDERS = (
    ('AWS ', 'Amazon S3 & S3 compatible'),
    ('S3 Unitel', 'Unitel Technologies'),
    ('S3 ', 'Amazon S3 & S3 compatible'),
    ('Azure', 'Microsoft Azure'),
    ('Cloud.ca', 'Cloud.ca'),
    ('FTP', 'FTP'),
    ('IBM COS', 'IBM Cloud Object Storage'),
    ('Infomaniak Public Cloud', 'Infomaniak Public Cloud'),
    ('Infomaniak Swiss Backup', 'Infomaniak Swiss Backup'),
    ('MEGA S4', 'MEGA S4'),
    ('Microsoft', 'Microsoft OneDrive & SharePoint'),
    ('OCI ', 'Oracle Cloud Infrastructure'),
    ('Openstack Swift', 'OpenStack Swift'),
    ('Rackspace', 'Rackspace Cloud Files'),
    ('pCloud', 'pCloud'),
)

_index = None


def fetch():
    """Repository index, downloaded once per process so that `invoke regenerate` does not repeat it"""
    global _index
    if _index is None:
        with urllib.request.urlopen(REPOSITORY + 'index.json', timeout=TIMEOUT) as response:
            _index = json.load(response)['profiles']
    return _index


def provider(name):
    for prefix, title in PROVIDERS:
        if name.startswith(prefix):
            return title
    return name.split('(')[0].strip()


def group(index):
    providers = {}
    for entry in index:
        filename = entry['filename']
        name = filename.removesuffix(EXTENSION).strip()
        providers.setdefault(provider(name), []).append({
            'name': name,
            'description': entry['description'] or name,
            'protocol': PROTOCOLS.get(entry['protocol'], entry['protocol']),
            'url': REPOSITORY + quote(filename),
        })
    return [{
        'name': title,
        'protocols': sorted({p['protocol'] for p in profiles}),
        'profiles': sorted(profiles, key=lambda p: p['description'].lower()),
    } for title, profiles in sorted(providers.items(), key=lambda item: item[0].lower())]


def add_profiles(generator):
    try:
        providers = group(fetch())
    except (OSError, ValueError, KeyError, TypeError) as e:
        log.warning('Connection profiles are not listed because the repository index is not available: %s', e)
        providers = []
    generator.context['PROFILES'] = providers
    generator.context['PROFILES_COUNT'] = sum(len(p['profiles']) for p in providers)


def register():
    signals.page_generator_finalized.connect(add_profiles)
