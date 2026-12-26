from app.retrieval.zoekt_search import search_code

results = search_code("createApplication")

for file in results["Result"]["Files"]:
    print("File:", file["FileName"])

    for match in file["LineMatches"]:
        print("Line:", match["LineNumber"])