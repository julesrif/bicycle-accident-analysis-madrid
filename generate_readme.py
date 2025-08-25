import os
import glob
from pathlib import Path

def organize_images():
    """Organizes images by categories based on their filenames"""
    
    # Get all PNG images
    images = glob.glob('output_graphs/*.png')
    
    categories = {
        'overview': {
            'title': '📊 General Analysis',
            'description': 'Overall variable distribution and categorical analysis',
            'images': []
        },
        'association': {
            'title': '🔗 Association Analysis',
            'description': 'Association strength analysis using Cramér\'s V',
            'images': []
        },
        'temporal': {
            'title': '📅 Temporal Analysis',
            'description': 'Distribution by years, months, days, and hours',
            'images': []
        },
        'yearly_maps': {
            'title': '🗺️ Yearly Maps',
            'description': 'Geographic distribution of accidents by year',
            'images': []
        },
        'district': {
            'title': '🏘️ District Analysis',
            'description': 'Demographic and population analysis by district',
            'images': []
        },
        'demographics': {
            'title': '👥 Demographic Analysis',
            'description': 'Analysis by age, sex, and reported usage',
            'images': []
        },
        'normalized': {
            'title': '📈 Normalized Analysis',
            'description': 'Normalized rates and adjusted distributions',
            'images': []
        }
    }
    
    # Classify images by category
    for img_path in images:
        filename = os.path.basename(img_path)
        
        if 'Association Strength Analysis' in filename:
            categories['association']['images'].append(img_path)
        elif 'Bicycle accidents Madrid - Year_' in filename:
            categories['yearly_maps']['images'].append(img_path)
        elif 'DISTRICT ANALYSIS' in filename:
            categories['district']['images'].append(img_path)
        elif any(keyword in filename for keyword in ['By sex and age', 'Analysis By Age Group']):
            categories['demographics']['images'].append(img_path)
        elif 'NORMALIZED' in filename:
            categories['normalized']['images'].append(img_path)
        elif any(keyword in filename for keyword in ['SERIES ANALYSIS', 'Hour', 'Day', 'Year', 'Month']):
            categories['temporal']['images'].append(img_path)
        elif any(keyword in filename for keyword in ['BINARY VARIABLES', 'CATEGORICAL ANALYSIS']):
            categories['overview']['images'].append(img_path)
        else:
            # If no category matches, put it in overview
            categories['overview']['images'].append(img_path)
    
    # Sort images within each category
    for category in categories.values():
        category['images'].sort()
    
    return categories

def generate_readme():
    """Generates the README.md with all images organized"""
    
    categories = organize_images()
    
    with open('README.md', 'w', encoding='utf-8') as f:
        # Main header
        f.write("# 🚴‍♂️ Bicycle Accidents Analysis in Madrid\n\n")
        f.write("This project contains a comprehensive analysis of bicycle accidents in Madrid, ")
        f.write("including temporal, geographic, demographic analysis and statistical associations.\n\n")
        
        # Table of contents
        f.write("## 📋 Analysis Index\n\n")
        for key, category in categories.items():
            if category['images']:  # Only show categories with images
                anchor = key.replace('_', '-')
                f.write(f"- [{category['title']}](#{anchor})\n")
        f.write("\n---\n\n")
        
        # Generate each section
        for key, category in categories.items():
            if not category['images']:  # Skip empty categories
                continue
                
            f.write(f"## {category['title']}\n\n")
            f.write(f"*{category['description']}*\n\n")
            
            # Show images
            for img_path in category['images']:
                filename = os.path.basename(img_path)
                # Clean filename to use as alt text
                clean_name = filename.replace('.png', '').replace('_', ' ')
                # Ensure forward slashes for GitHub compatibility and handle multiple spaces
                github_path = img_path.replace('\\', '/')
                # Handle special characters that might cause issues
                github_path = github_path.replace(' ', '%20').replace('#', '%23')
                f.write(f"### {clean_name}\n\n")
                f.write(f"![{clean_name}]({github_path})\n\n")
            
            f.write("---\n\n")
        
        # Footer
        f.write("## 📊 Project Summary\n\n")
        total_images = sum(len(cat['images']) for cat in categories.values())
        f.write(f"**Total generated charts:** {total_images}\n\n")
        f.write("This analysis includes:\n")
        f.write("- Statistical association analysis\n")
        f.write("- Temporal and geographic distribution\n")
        f.write("- Demographic and district analysis\n")
        f.write("- Heat maps and interactive visualizations\n")
        f.write("- Population-adjusted normalized rates\n\n")
        f.write("*Last update: Automatically generated*\n")

if __name__ == "__main__":
    # Check if output_graphs folder exists
    if not os.path.exists('output_graphs'):
        print("❌ Error: 'output_graphs' folder not found")
        print("Make sure to run this script from the project root directory.")
    else:
        generate_readme()
        print("✅ README.md generated successfully!")
        print("📁 Check the README.md file to see the result.")