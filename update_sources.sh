#!/bin/bash
#
# Update Documentation Sources
# =============================
#
# Downloads/updates local copies of online documentation.
# This script is a wrapper around the Python downloader.
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOCS_DIR="$SCRIPT_DIR/docs"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}7D2D Documentation Updater${NC}"
echo -e "${GREEN}=========================================${NC}"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: python3 is not installed!${NC}"
    echo "Please install Python 3.6+ to use this script."
    exit 1
fi

# Check if docs directory exists
if [ ! -d "$DOCS_DIR" ]; then
    echo -e "${YELLOW}Creating docs directory...${NC}"
    mkdir -p "$DOCS_DIR"
fi

# Run the Python downloader
cd "$DOCS_DIR"

if [ "$1" == "--force" ]; then
    echo -e "${YELLOW}Force mode: Re-downloading all sources${NC}"
    python3 download_sources.py --force
else
    python3 download_sources.py
fi

# Return to original directory
cd "$SCRIPT_DIR"

echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}Update complete!${NC}"
echo -e "${GREEN}=========================================${NC}"
echo ""
echo "Documentation cached in: $DOCS_DIR"
echo ""
echo "To search the documentation, use:"
echo "  python3 parsers/search_docs.py \"your query\""
echo ""

