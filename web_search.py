from ddgs import DDGS

def search_company(company_name, role):
    query = f"{company_name} {role} required skills interview experience 2025 2026"
    print(f"\n🔍 Searching for: {query}\n")
    
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append(r['body'])
    
    return "\n".join(results)

# Test it
company = input("Enter company name: ")
role = input("Enter role: ")

result = search_company(company, role)
print("\n📊 Search Results:")
print(result)