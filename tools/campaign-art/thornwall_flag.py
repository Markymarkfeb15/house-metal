import math,json
# the top of the highest roof, in the castle's own units, after the squeeze
G={1:(-1.0*.95,-.9,8.9),2:(-2.6*.95,-1.2,11.7),3:(-3.6*.95,-1.3,13.9),4:(-4.3*.95*.86,-1.1*.86,19.4*.86),5:(4.2*.95*.94,2.8*.94,29.7*.94),6:(4.2*.95,2.8,37.5)};O={}
T=math.radians(-24)
for l,(x,y,z) in G.items():u=x*math.cos(T)-y*math.sin(T);v=x*math.sin(T)+y*math.cos(T);O[str(l)]=[round(u,1),round(v*.6+z*.8,1)]
F=''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../assets/campaign3d/house-castles-art.js';s=open(F).read();i=s.index('"Thornwall":');j=s.index('"flag":{',i);e=s.index('}',j);s=s[:j]+'"flag":'+json.dumps(O,separators=(',',':'))+s[e+1:];open(F,'w').write(s);print(O)
