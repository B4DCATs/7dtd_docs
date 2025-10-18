#!/bin/bash
#
# Build script for SimpleCSharpMod
# Compiles the mod and copies it to the game's Mods directory
#

set -e  # Exit on error

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

PROJECT="SimpleCSharpMod.csproj"
CONFIG="Release"

echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}Building SimpleCSharpMod...${NC}"
echo -e "${GREEN}=========================================${NC}"

# Check if dotnet is installed
if ! command -v dotnet &> /dev/null; then
    echo -e "${RED}ERROR: dotnet SDK is not installed!${NC}"
    echo "Please install .NET SDK from https://dotnet.microsoft.com/download"
    exit 1
fi

# Check if project file exists
if [ ! -f "$PROJECT" ]; then
    echo -e "${RED}ERROR: $PROJECT not found!${NC}"
    exit 1
fi

# Clean previous build
echo -e "${YELLOW}Cleaning previous build...${NC}"
dotnet clean "$PROJECT" -c "$CONFIG"

# Build the project
echo -e "${YELLOW}Building project in $CONFIG mode...${NC}"
dotnet build "$PROJECT" -c "$CONFIG"

# Check if build was successful
if [ $? -eq 0 ]; then
    echo -e "${GREEN}=========================================${NC}"
    echo -e "${GREEN}Build completed successfully!${NC}"
    echo -e "${GREEN}The mod has been automatically copied to${NC}"
    echo -e "${GREEN}the game's Mods directory.${NC}"
    echo -e "${GREEN}=========================================${NC}"
    echo ""
    echo -e "${YELLOW}Next steps:${NC}"
    echo "1. Launch 7 Days to Die with EAC disabled"
    echo "2. Check the logs for '[SimpleCSharpMod] Loaded successfully!'"
    echo "3. Test the mod features in-game"
else
    echo -e "${RED}=========================================${NC}"
    echo -e "${RED}Build failed!${NC}"
    echo -e "${RED}Check the error messages above.${NC}"
    echo -e "${RED}=========================================${NC}"
    exit 1
fi

