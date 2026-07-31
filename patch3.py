import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Extract #previas
previas_regex = re.compile(r'(<section id="previas">.*?</section>\n)', re.DOTALL)
previas_match = previas_regex.search(content)

if previas_match:
    previas_html = previas_match.group(1)
    
    # Remove #previas from its current position
    content = content.replace(previas_html, '')
    
    # Insert before #planos
    planos_index = content.find('<section id="planos" class="pricing-section">')
    if planos_index != -1:
        content = content[:planos_index] + previas_html + content[planos_index:]
    else:
        print("Error: Could not find #planos")
else:
    print("Error: Could not find #previas")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Patch applied successfully.")
