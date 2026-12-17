import argparse
import os

def list_sites:
 # Placeholder: in real code this would read the site config
 sites = ["nhentai", "e-hentai", "pixiv"]
 for s in sites:
 print(s)

def clear_cache:
 cache_dir = os.path.expanduser("~/.adult-archive/cache")
 if os.path.isdir(cache_dir):
 for root, dirs, files in os.walk(cache_dir):
 for f in files:
 os.remove(os.path.join(root, f))
 print("Cache cleared")
 else:
 print("No cache directory found")

def main:
 parser = argparse.ArgumentParser(prog="adult-archive-cli")
 sub = parser.add_subparsers(dest="cmd")
 sub.add_parser("list-sites", help="Show supported sites")
 sub.add_parser("clear-cache", help="Remove downloaded cache files")
 args = parser.parse_args
 if args.cmd == "list-sites":
 list_sites
 elif args.cmd == "clear-cache":
 clear_cache
 else:
 parser.print_help

if __name__ == "__main__":
 main