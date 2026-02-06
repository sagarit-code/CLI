from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from pathlib import Path



x=Path.cwd()

lists_of_all_files=[]
chunks=[]
for i in x.iterdir():
    if i.suffix==".py":
        lists_of_all_files.append(i.name)
        chunks.append({
            "path":i.name,
            "content":i.read_text(encoding="utf-8",errors="ignore")
            })





