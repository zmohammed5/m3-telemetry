# Documentation Images

This directory contains diagrams and screenshots for the BMW M3 DAQ System documentation.

## Available Diagrams

### System Overview
- **File**: `system_overview.txt` (ASCII diagram)
- **Referenced as**: `system_overview.jpg` in documentation
- **Purpose**: Shows complete system architecture from hardware to software to storage layers
- **Content**: Data flow diagram showing sensor inputs, processing layers, and output formats

### Wiring Diagram
- **File**: `wiring_diagram.txt` (ASCII diagram)
- **Referenced as**: `wiring_diagram.png` in documentation
- **Purpose**: Complete wiring schematic for all sensors and connections
- **Content**: Raspberry Pi GPIO pinout, sensor connections, power supply details, safety notes

### Dashboard Screenshot
- **File**: `dashboard_screenshot.txt` (ASCII mockup)
- **Referenced as**: `dashboard_screenshot.png` in documentation
- **Purpose**: Visual representation of the web dashboard interface
- **Content**: Layout of gauges, live data, lap timing, and controls

## File Format Note

The diagrams are provided as text-based ASCII representations. For production use or documentation publication, these can be converted to PNG/JPG images using:

1. **Screenshot**: Take a screenshot of the rendered text in a monospace font terminal
2. **Diagramming Tools**: Recreate in tools like:
   - Draw.io / diagrams.net
   - Lucidchart
   - Inkscape
   - GIMP or Photoshop
3. **Automatic Conversion**: Use tools like:
   - `ditaa` (DIagrams Through Ascii Art)
   - `asciiflow` for online editing
   - `graphviz` for automated diagram generation

## Color Scheme for Images

When creating visual versions, use the BMW M colors:

- **Primary Blue**: #00a3ff (M Sport Blue)
- **Dark Background**: #1a1a1a
- **Light Text**: #ffffff
- **Warning**: #ffaa00 (Amber)
- **Error**: #ff0000 (Red)
- **Success**: #00ff00 (Green)

## Image Specifications

Recommended specifications for final images:

- **Format**: PNG (for diagrams), JPG (for screenshots)
- **Resolution**: 150 DPI minimum
- **Width**: 1200-1600px for documentation
- **Compression**: Optimize for web (50-70% quality for JPG)

## Generating Images

To generate proper image files from the text diagrams:

### Using ditaa (Diagrams Through Ascii Art)

```bash
# Install ditaa
sudo apt-get install ditaa

# Convert text to image
ditaa system_overview.txt system_overview.png
ditaa wiring_diagram.txt wiring_diagram.png
ditaa dashboard_screenshot.txt dashboard_screenshot.png
```

### Using Screenshot

```bash
# Display in terminal with monospace font
cat system_overview.txt

# Take screenshot using scrot or similar
scrot system_overview.jpg

# Or use ImageMagick to convert
convert -pointsize 12 -font Courier label:@system_overview.txt system_overview.png
```

### Manual Creation

For best results, manually recreate these diagrams using professional diagramming software:

1. Open the .txt file to see the layout
2. Recreate in your preferred tool (Draw.io, Inkscape, etc.)
3. Export as PNG/JPG with appropriate resolution
4. Replace the referenced filenames in documentation

## Current Status

The current diagrams are text-based ASCII representations. They are functional for understanding the system but should be converted to proper images for:

- Public documentation
- GitHub README display
- Professional presentations
- Publication or reports

## Related Documentation

- [Main README](../../README.md) - References system_overview.jpg
- [Documentation Index](../README.md) - References all diagram files
- [Wiring Guide](../wiring.md) - Detailed wiring instructions (if exists)
