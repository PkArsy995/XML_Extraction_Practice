import xml.etree.ElementTree as ET
iter_parse = ET.iterparse('/Users/peterarsanious/Documents/Bioinformatics_Notes/Python/Practicals/Data 2/pubmed_24009636.xml')
Fore_Name=None
for event, elem in iter_parse:
    if "LastName" in elem.tag:
        Last_Name=elem.text
    if "ForeName" in elem.tag and Fore_Name is None:
        Fore_Name=elem.text[0]
    if "Year" in elem.tag:
         Year=elem.text
    if "Title" in elem.tag:
        Title=elem.text
    if "Volume" in elem.tag:
        Volume=elem.text
    if "Issue" == elem.tag:
        Issue=elem.text
    if "MedlinePgn" in elem.tag:
        MedlinePgn=elem.text
print(Last_Name, Fore_Name, Year, Title, Volume, Issue, MedlinePgn)