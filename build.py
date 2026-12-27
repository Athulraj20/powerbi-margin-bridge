from pathlib import Path
import json

def save(file, data):
    path = Path(file)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2)+"\n",encoding="utf8")

save("Margin.pbip",dict(version="1.0",artifacts=[dict(report=dict(path="Margin.Report"))],settings=dict(enableAutoRecovery=True)))
save("Margin.Report/definition.pbir",dict(version="4.0",datasetReference=dict(byPath=dict(path="../Margin.SemanticModel"))))
save("Margin.SemanticModel/definition.pbism",dict(version="1.0",settings={}))
fields="Region Product Month Q0 P0 C0 Q1 P1 C1".split()
m="""let
  Records = List.Transform({0..23999}, (i) =>
    let r=Number.Mod(i,4), p=Number.Mod(Number.IntegerDivide(i,4),5),
        q=10+Number.Mod(i,17), price=80+10*p, cost=50+5*p
    in {{"North","South","East","West"}{r},{"Core","Plus","Pro","Max","Lite"}{p},
        1+Number.Mod(Number.IntegerDivide(i,20),12),q,price,cost,q+3,price+r-2,cost+p}),
  Sales = Table.FromRows(Records, type table [Region=text, Product=text, Month=Int64.Type,Q0=Int64.Type,P0=Int64.Type,C0=Int64.Type,Q1=Int64.Type,P1=Int64.Type,C1=Int64.Type])
in Sales"""
measures={}
for line in Path("measures.dax").read_text().splitlines():
    if line:
        k,v=line.split(" = ",1)
        measures[k]=v
table=dict(name="Sales",columns=[dict(name=f,dataType="string" if i<2 else "int64",sourceColumn=f,summarizeBy="none") for i,f in enumerate(fields)],measures=[dict(name=k,expression=v,formatString="0.00%" if k=="Margin" else "#,0") for k,v in measures.items()],partitions=[dict(name="Sales",mode="import",source=dict(type="m",expression=m.splitlines()))])
save("Margin.SemanticModel/model.bim",dict(name="Margin",compatibilityLevel=1567,model=dict(defaultPowerBIDataSourceVersion="powerBI_V3",culture="en-US",tables=[table])))
root="Margin.Report/definition/"
def schema(kind,v="1.0.0"):
    return {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"+kind+"/"+v+"/schema.json"}
save(root+"version.json",{**schema("versionMetadata"),"version":"2.0.0"})
save(root+"report.json",{**schema("report","2.0.0"),"themeCollection":{"baseTheme":{"name":"CY24SU10","reportVersionAtImport":"5.59","type":"SharedResources"}},"resourcePackages":[]})
page="af100000000000000001"
save(root+"pages/pages.json",{**schema("pagesMetadata"),"pageOrder":[page],"activePageName":page})
root+="pages/"+page+"/"
save(root+"page.json",{**schema("page"),"name":page,"displayName":"Profit drivers","displayOption":"FitToPage","width":1280,"height":720})
def visual(i,kind,x,y,w,h,title,**roles):
    name=f"{i:020d}"
    def bind(k):
        return dict(field={"Measure" if k in measures else "Column":dict(Expression=dict(SourceRef=dict(Entity="Sales")),Property=k)},queryRef="Sales."+k)
    states={r:dict(projections=[bind(k) for k in keys]) for r,keys in roles.items()}
    def lit(v):
        return {"expr":{"Literal":{"Value":v}}}
    obj=dict(title=[dict(properties=dict(show=lit("true"),text=lit("'"+title+"'")))])
    spec=dict(visualType=kind,query=dict(queryState=states),visualContainerObjects=obj,drillFilterOtherVisuals=True)
    save(root+"visuals/"+name+"/visual.json",{**schema("visualContainer","2.1.0"),"name":name,"position":dict(x=x,y=y,width=w,height=h,z=i,tabOrder=i),"visual":spec})
for i,k in enumerate(["Region","Product"]):
    visual(i,"slicer",16+i*260,12,248,164,k,Values=[k])
for i,k in enumerate(["Revenue","Profit","Margin"]):
    visual(2+i,"card",536+i*244,12,232,164,k,Values=[k])
visual(5,"clusteredColumnChart",16,192,610,290,"Profit by product",Category=["Product"],Y=["Base Profit","Profit"])
visual(6,"barChart",640,192,624,290,"Contribution by region",Category=["Region"],Y=["Volume Effect","Price Effect","Cost Effect"])
visual(7,"tableEx",16,496,1248,208,"Reconciliation | Check should equal zero",Values=["Product","Base Profit","Volume Effect","Price Effect","Cost Effect","Profit","Margin","Check"])
