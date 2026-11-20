import os
import re
from html.parser import HTMLParser

class LinkAndTagChecker(HTMLParser):
    def __init__(self, file_path, base_dir):
        super().__init__()
        self.file_path = file_path
        self.base_dir = base_dir
        self.file_dir = os.path.dirname(file_path)
        self.h1_count = 0
        self.title = None
        self.in_title = False
        self.meta_desc = None
        self.viewport = False
        self.links = []
        self.images = []
        self.anchors = set()
        self.forms = []
        self.current_form = None
        self.buttons = []
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        if 'id' in attrs_dict:
            self.anchors.add(attrs_dict['id'])
            
        if tag == 'h1':
            self.h1_count += 1
            
        elif tag == 'title':
            self.in_title = True
            
        elif tag == 'meta':
            if attrs_dict.get('name') == 'description':
                self.meta_desc = attrs_dict.get('content')
            elif attrs_dict.get('name') == 'viewport':
                self.viewport = True
                
        elif tag == 'a':
            if 'href' in attrs_dict:
                self.links.append(attrs_dict['href'])
                
        elif tag == 'img':
            self.images.append({
                'src': attrs_dict.get('src'),
                'alt': attrs_dict.get('alt'),
                'loading': attrs_dict.get('loading')
            })
            
        elif tag == 'form':
            self.current_form = {'id': attrs_dict.get('id'), 'class': attrs_dict.get('class'), 'inputs': []}
            self.forms.append(self.current_form)
            
        elif tag == 'input' and self.current_form:
            self.current_form['inputs'].append(attrs_dict)
            
        elif tag == 'button':
            self.buttons.append(attrs_dict)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'form':
            self.current_form = None

    def handle_data(self, data):
        if self.in_title:
            self.title = data.strip()

def run_tests():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    html_files = []
    
    for root, dirs, files in os.walk(base_dir):
        if 'data' in root or '.git' in root or 'node_modules' in root:
            continue
        for f in files:
            if f.endswith('.html') and not f.startswith('IndieCare-Homepage-Redesign-Reference'):
                html_files.append(os.path.join(root, f))
                
    print(f"Discovered {len(html_files)} HTML pages to test.")
    
    total_checks = 0
    passed_checks = 0
    errors = []
    
    for hf in sorted(html_files):
        rel_path = os.path.relpath(hf, base_dir)
        with open(hf, 'r', encoding='utf-8') as f:
            content = f.read()
            
        parser = LinkAndTagChecker(hf, base_dir)
        parser.feed(content)
        
        # Check 1: Viewport meta
        total_checks += 1
        if parser.viewport:
            passed_checks += 1
        else:
            errors.append(f"[{rel_path}] Missing viewport meta tag")
            
        # Check 2: Title tag
        total_checks += 1
        if parser.title:
            passed_checks += 1
        else:
            errors.append(f"[{rel_path}] Missing or empty <title>")
            
        # Check 3: Exactly one H1 per page
        total_checks += 1
        if parser.h1_count == 1:
            passed_checks += 1
        elif parser.h1_count == 0:
            errors.append(f"[{rel_path}] No <h1> tag found")
        else:
            errors.append(f"[{rel_path}] Multiple <h1> tags found ({parser.h1_count})")
            
        # Check 4: Images have alt attributes
        for img in parser.images:
            total_checks += 1
            if img['alt'] is not None and len(img['alt'].strip()) > 0:
                passed_checks += 1
            else:
                errors.append(f"[{rel_path}] Image missing alt attribute: {img.get('src')}")
                
        # Check 5: Internal links validity
        for link in parser.links:
            if link.startswith('#') or link.startswith('mailto:') or link.startswith('tel:') or link.startswith('http'):
                continue
            total_checks += 1
            
            # Resolve relative link
            clean_link = link.split('#')[0].split('?')[0]
            if not clean_link:
                passed_checks += 1
                continue
                
            if clean_link.startswith('/'):
                resolved_target = os.path.normpath(os.path.join(base_dir, clean_link.lstrip('/')))
            else:
                resolved_target = os.path.normpath(os.path.join(os.path.dirname(hf), clean_link))
            if os.path.isdir(resolved_target):
                index_target = os.path.join(resolved_target, 'index.html')
                if os.path.exists(index_target):
                    passed_checks += 1
                else:
                    errors.append(f"[{rel_path}] Broken internal directory link: '{link}' -> '{index_target}' not found")
            elif os.path.exists(resolved_target):
                passed_checks += 1
            else:
                errors.append(f"[{rel_path}] Broken internal link: '{link}' -> '{resolved_target}' not found")

    print("\n" + "=" * 60)
    print("HTML QUALITY, SEO & LINK INTEGRITY TEST RESULTS")
    print("=" * 60)
    print(f"Total Pages Checked: {len(html_files)}")
    print(f"Total Structural & Link Assertions: {total_checks}")
    print(f"Passed: {passed_checks}")
    print(f"Failed: {len(errors)}")
    
    if errors:
        print("\nERRORS DETECTED:")
        for e in errors[:25]:
            print("  ✕", e)
        if len(errors) > 25:
            print(f"  ... and {len(errors) - 25} more errors.")
        return False
    else:
        print("\nALL AUTOMATED TESTS PASSED WITH ZERO ERRORS!")
        return True

if __name__ == '__main__':
    success = run_tests()
    exit(0 if success else 1)
