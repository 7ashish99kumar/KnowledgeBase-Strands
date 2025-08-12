from strands.tools.decorator import tool

@tool
def add_to_pq():
    print("Adding audit item to Priority Crawl Queue")

@tool
def add_to_prm():
    print("Adding audit item to Mapping Correction Queue")