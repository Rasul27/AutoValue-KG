import app as p,json
from pathlib import Path
client=p.app.test_client()
html=client.get('/').text
data={}
for name,g in p.d.groupby('car'):
    years=list(range(int(g.year.min()),int(g.year.max())+1))
    x=p.X.loc[[g.index[0]]*len(years)].copy()
    x['year']=years
    x['liters']=g.liters.median() if g.liters.notna().any() else -1
    data[name]=[years[0],p.forest.predict(x).round().astype(int).tolist(),len(g),int(g.price.median())]
assert str(data['Toyota Camry'][1][18]) in client.get('/?car=Toyota+Camry&year=2015').text.replace(',','')
html=html.replace('onchange="this.form.year.disabled=true;this.form.submit()"','').replace('href="/"','href="demo.html"')
script="""<p><a href="Report.html">Project report</a> · Демо с заранее рассчитанными прогнозами Random Forest. Графики показывают всю выборку.</p><script>
const db=DATA, form=document.querySelector('form'), c=form.elements.car,y=form.elements.year,out=form.nextElementSibling;
function show(reset){
 if(!c.value){location.href='demo.html';return}
 let [start,prices,n,median]=db[c.value],end=start+prices.length-1;
 y.min=start;y.max=end;if(reset)y.value=c.value=='Toyota Camry'?2015:Math.floor((start+end)/2);
 out.textContent=c.value+' · '+start+'–'+end+' · '+n+' объявл. · Медиана '+median.toLocaleString('ru')+' сом · Прогноз '+prices[y.value-start].toLocaleString('ru')+' сом'+(n<5?' · Мало данных':'');
 document.querySelectorAll('table:last-of-type').item(1).querySelectorAll('tr').forEach(r=>r.hidden=!!r.querySelector('td')&&r.cells[0].textContent!==c.value)
}
c.onchange=()=>show(true);form.onsubmit=e=>{e.preventDefault();show(false)}
</script>""".replace('DATA',json.dumps(data))
Path('demo.html').write_text(html.replace('</form>','</form>').replace('</html>',script+'</html>'),encoding='utf8')

