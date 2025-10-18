#!/usr/bin/env python3
"""
Documentation Downloader
========================

Downloads HTML/text versions of online documentation sources.

Usage:
    python3 download_sources.py
    python3 download_sources.py --force  # Re-download even if exists
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import time


class SourceDownloader:
    def __init__(self, force=False):
        self.force = force
        self.docs_dir = Path(__file__).parent
        self.guidemap_path = self.docs_dir.parent / "guidemap.json"
        self.download_log = []
        
        # User agent to avoid being blocked
        self.user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    
    def load_guidemap(self):
        """Load source list from guidemap.json"""
        if not self.guidemap_path.exists():
            print(f"Error: guidemap.json not found at {self.guidemap_path}")
            sys.exit(1)
        
        with open(self.guidemap_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def download_url(self, url: str, output_path: Path) -> bool:
        """Download a URL to a file"""
        try:
            print(f"Downloading: {url}")
            
            # Create request with user agent
            req = Request(url, headers={'User-Agent': self.user_agent})
            
            # Download
            with urlopen(req, timeout=30) as response:
                content = response.read()
            
            # Save to file
            with open(output_path, 'wb') as f:
                f.write(content)
            
            print(f"  ✓ Saved to: {output_path.name}")
            
            self.download_log.append({
                'url': url,
                'file': str(output_path),
                'status': 'success',
                'size': len(content),
                'timestamp': datetime.now().isoformat()
            })
            
            return True
            
        except HTTPError as e:
            print(f"  ✗ HTTP Error {e.code}: {e.reason}")
            self.download_log.append({
                'url': url,
                'file': str(output_path),
                'status': 'failed',
                'error': f"HTTP {e.code}: {e.reason}",
                'timestamp': datetime.now().isoformat()
            })
            return False
            
        except URLError as e:
            print(f"  ✗ URL Error: {e.reason}")
            self.download_log.append({
                'url': url,
                'file': str(output_path),
                'status': 'failed',
                'error': f"URL Error: {e.reason}",
                'timestamp': datetime.now().isoformat()
            })
            return False
            
        except Exception as e:
            print(f"  ✗ Error: {e}")
            self.download_log.append({
                'url': url,
                'file': str(output_path),
                'status': 'failed',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            })
            return False
    
    def download_all(self):
        """Download all sources from guidemap"""
        guidemap = self.load_guidemap()
        sources = guidemap.get('sources', [])
        
        print(f"\n{'='*60}")
        print(f"Documentation Downloader")
        print(f"{'='*60}\n")
        print(f"Found {len(sources)} source(s) in guidemap")
        print(f"Download directory: {self.docs_dir}\n")
        
        downloadable = [s for s in sources if s.get('auto_download') and s.get('local_path')]
        skipped = [s for s in sources if not s.get('auto_download')]
        
        print(f"Downloadable: {len(downloadable)}")
        print(f"Skipped (manual download required): {len(skipped)}\n")
        
        # Download each source
        success_count = 0
        for i, source in enumerate(downloadable, start=1):
            url = source['url']
            local_path = self.docs_dir.parent / source['local_path']
            
            # Create parent directory if needed
            local_path.parent.mkdir(parents=True, exist_ok=True)
            
            print(f"[{i}/{len(downloadable)}] {source['title']}")
            
            # Skip if exists and not forcing
            if local_path.exists() and not self.force:
                print(f"  ⊘ Already exists (use --force to re-download)")
                self.download_log.append({
                    'url': url,
                    'file': str(local_path),
                    'status': 'skipped',
                    'reason': 'already exists',
                    'timestamp': datetime.now().isoformat()
                })
            else:
                if self.download_url(url, local_path):
                    success_count += 1
                
                # Be nice to servers - wait between requests
                if i < len(downloadable):
                    time.sleep(2)
            
            print()
        
        # Print summary
        print(f"{'='*60}")
        print(f"Download Summary")
        print(f"{'='*60}")
        print(f"Total sources: {len(sources)}")
        print(f"Downloaded successfully: {success_count}")
        print(f"Failed: {len([l for l in self.download_log if l.get('status') == 'failed'])}")
        print(f"Skipped: {len([l for l in self.download_log if l.get('status') == 'skipped'])}")
        print(f"Manual download required: {len(skipped)}")
        
        if skipped:
            print(f"\nSources requiring manual download:")
            for source in skipped:
                print(f"  - {source['title']}")
                print(f"    URL: {source['url']}")
                if 'notes' in source:
                    print(f"    Note: {source['notes']}")
        
        print(f"{'='*60}\n")
        
        # Save log
        log_file = self.docs_dir / "download_log.json"
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'downloads': self.download_log
            }, f, indent=2)
        
        print(f"Download log saved to: {log_file}\n")


def main():
    parser = argparse.ArgumentParser(
        description='Download documentation sources for 7D2D modding'
    )
    parser.add_argument('--force', action='store_true',
                       help='Re-download even if files exist')
    
    args = parser.parse_args()
    
    downloader = SourceDownloader(force=args.force)
    downloader.download_all()


if __name__ == "__main__":
    main()

