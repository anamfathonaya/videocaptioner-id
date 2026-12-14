#!/bin/bash
# Extract translation strings from Python code to .ts files
# Auto-removes obsolete entries
# Usage: ./scripts/trans-extract.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
TRANS_DIR="$PROJECT_ROOT/resource/translations"

echo "🔍 Extracting translation strings..."
echo ""

cd "$PROJECT_ROOT"

# Check if pylupdate5 is available
PYLUPDATE=""
if command -v pylupdate5 &> /dev/null; then
    PYLUPDATE="pylupdate5"
elif [ -x "$PROJECT_ROOT/.venv/bin/pylupdate5" ]; then
    PYLUPDATE="$PROJECT_ROOT/.venv/bin/pylupdate5"
else
    echo "❌ pylupdate5 not found"
    exit 1
fi

# Extract all tr() calls from Python files to .ts files
echo "📝 Scanning tr() calls in Python code..."

$PYLUPDATE -verbose \
    $(find videocaptioner/ui -name "*.py" | sort) \
    -ts "$TRANS_DIR/VideoCaptioner_zh_CN.ts" \
    -ts "$TRANS_DIR/VideoCaptioner_zh_HK.ts" \
    -ts "$TRANS_DIR/VideoCaptioner_en_US.ts" \
    -ts "$TRANS_DIR/VideoCaptioner_id_ID.ts"

# Remove obsolete translations
echo ""
echo "🧹 Cleaning obsolete translations..."

for ts_file in "$TRANS_DIR"/*.ts; do
    if [ -f "$ts_file" ]; then
        filename=$(basename "$ts_file")

        # Count obsolete entries before removal
        obsolete_count=$(grep -c 'type="obsolete"' "$ts_file" 2>/dev/null || echo "0")
        obsolete_count=$(echo "$obsolete_count" | head -1)  # Ensure single value

        if [ "$obsolete_count" -gt 0 ] 2>/dev/null; then
            # Remove obsolete messages safely via XML parser
            python3 << EOF
import xml.etree.ElementTree as ET
from pathlib import Path

ts_path = Path("$ts_file")
tree = ET.parse(ts_path)
root = tree.getroot()
for ctx in list(root.findall("context")):
    for msg in list(ctx.findall("message")):
        tr_el = msg.find("translation")
        if tr_el is not None and tr_el.attrib.get("type") == "obsolete":
            ctx.remove(msg)
    if not ctx.findall("message"):
        root.remove(ctx)

ET.indent(tree, space="    ")
xml_body = ET.tostring(root, encoding="unicode")
ts_path.write_text('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n' + xml_body + '\n', encoding="utf-8")
EOF

            echo "   ✓ $filename: Removed $obsolete_count obsolete entries"
        else
            echo "   ✓ $filename: No obsolete entries"
        fi
    fi
done

echo ""
echo "✅ Translation strings extracted and cleaned successfully!"
echo "📁 Translation files: resource/translations/"
echo ""
echo "💡 Next steps:"
echo "   1. Edit translations with Qt Linguist: linguist resource/translations/VideoCaptioner_en_US.ts"
echo "   2. Or compile directly: ./scripts/trans-compile.sh"
