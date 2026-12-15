from pathlib import Path
root=Path(__file__).resolve().parent
checks="""<script>
onload=()=>{
 let ok=true;
 function check(x){if(!x)ok=false}
 check(document.images[0].naturalWidth>0 && document.querySelectorAll('#annual tr').length===4);
 check(document.querySelectorAll('#plot polyline').length===2);
 document.querySelectorAll('details').forEach(x=>x.open=true);
 for(let [id,n,target] of [['weights',2,'change'],['areas',5,'geo'],['list',5,'station']]){
 let buttons=document.querySelectorAll('#'+id+' button'),values=new Set();
 check(buttons.length===n);
 buttons.forEach(b=>{b.click();check(b.getAttribute('aria-pressed')==='true');values.add(document.getElementById(target).innerText);
 check(document.documentElement.scrollWidth<=innerWidth)});
 check(values.size===n)
 }
 check(document.getElementById('change').innerText.includes('0.67'));
 check(document.getElementById('station').innerText.includes('2.61'));
 check(document.getElementById('geo').innerText.includes('No Staten Island'));
 document.querySelectorAll('a[href^="#"]').forEach(a=>check(document.querySelector(a.hash)));
 document.title=(ok?'PASS':'FAIL')+' '+innerWidth+' '+document.documentElement.scrollWidth;
}
</script>"""
import html
source=(root/'index.html').read_text(encoding='utf8').replace('</html>',checks+'</html>')
page='<meta charset=utf-8><body><h1>Layout and interaction tests</h1>'
for w in [1440,390,320]:
    page+=f'<p id="r{w}"></p><iframe width="{w}" height="850" srcdoc="{html.escape(source)}" onload="document.getElementById(&quot;r{w}&quot;).textContent=this.contentDocument.title"></iframe>'
(root/'check.html').write_text(page,encoding='utf8')
