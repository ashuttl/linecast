// The fields, a shader each: the planet, the sky, the Moon, a day and a year
// of sunshine, a table of heights as colour.
import { Program } from "./gl.js";

const COMMON = `
float sat(float x){return clamp(x,0.,1.);}
vec2 lonlat(vec3 g){return vec2(atan(g.y,g.x),asin(clamp(g.z,-1.,1.)));}
vec2 uvOf(vec2 ll){return vec2(ll.x/(2.*PI)+.5,.5-ll.y/PI);}
float hash(vec3 p){uvec3 q=uvec3(ivec3(p)+4096)*uvec3(1597334673u,3812015801u,2798796415u);uint n=(q.x^q.y^q.z)*1597334673u;n^=n>>15;return float(n*2246822519u)*(1./4294967295.);}
float noise(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
// east and north slope from a sheet with one stacked over the other
vec2 slope(sampler2D t,vec2 uv,float lod,float full){float v=clamp(uv.y,.002,.998)*.5;
vec2 s=vec2(textureLod(t,vec2(uv.x,v),lod).r,textureLod(t,vec2(uv.x,v+.5),lod).r)*2.0078-1.0039;
return sign(s)*s*s*full;}
`;

export const planet = new Program(COMMON + `
uniform vec2 uC;uniform float uR;uniform mat3 uGeo;uniform vec3 uSun;uniform vec3 uBg;
uniform sampler2D uEarth,uRelief,uLights;uniform sampler3D uInks;
uniform sampler2DArray uSat,uCover,uRain,uSnow,uRadar,uTemp;uniform sampler2D uRainInk,uSnowInk,uTempInk;
uniform vec3 uNight,uCloudDay,uCloudNight,uCity,uAir,uSea,uLand,uDusk;
uniform vec3 uSatAt,uCoverAt,uRainAt;uniform float uCloud,uForecast,uDaylight,uRadarStyle,uRain1,uRadar1,uRadarFrame,uTemp1,uRelief1;
float cloudAt(vec2 uv,vec3 g,float lod){float s=0.;
if(uForecast<1.)s=mix(textureLod(uSat,vec3(uv,uSatAt.x),lod).r,textureLod(uSat,vec3(uv,uSatAt.y),lod).r,uSatAt.z);
if(uForecast>0.){float c=mix(textureLod(uCover,vec3(uv,uCoverAt.x),0.).r,textureLod(uCover,vec3(uv,uCoverAt.y),0.).r,uCoverAt.z);
// the model says how much cloud, a degree at a time; the billows are drawn
vec3 w=g*vec3(9.,9.,14.);w+=vec3(noise(w),noise(w+17.),noise(w+31.))*1.6;
float n=noise(w)*.42+noise(w*2.1+5.)*.28+noise(w*4.3+9.)*.18+noise(w*8.7+3.)*.12;
c=smoothstep(.32,1.02,c*.86+(n-.5)*1.15)*.9;s=mix(s,c,uForecast);}return s;}
vec4 rainInk(float dbz,float snow){float x=(dbz-10.)/52.;float a=.25+.75*sat((dbz-10.)/20.);a*=smoothstep(6.,11.,dbz);
vec3 c=mix(texture(uRainInk,vec2(x,.5)).rgb,texture(uSnowInk,vec2(x,.5)).rgb,snow);return vec4(c,a);}
void main(){vec2 d=(at()-uC)/uR;d.y=-d.y;float r2=dot(d,d),r=sqrt(r2);
vec3 sky=uBg;
float edge=sat((1.-r)*uR+.5);
vec3 sv=uSun*uGeo; // the sun as the viewer sees it
if(uRadarStyle<.5&&r>1.-2./uR){float lit=uDaylight>0.?sat(dot(normalize(vec3(d,.0)),sv)*.9+.45):.8;
float h=(r-1.)*uR/max(6.,uR*.05);sky=mix(sky,uAir,exp(-max(h,0.)*1.6)*.75*lit*step(h,4.));}
if(edge<=0.){o=vec4(sky,1);return;}
float z=sqrt(max(0.,1.-r2));vec3 n=vec3(d,z),g=uGeo*n;vec2 ll=lonlat(g),uv=uvOf(ll);
float cl=max(.06,cos(ll.y));
float px=1./(uR*max(z,.12)),lod=log2(px*float(textureSize(uEarth,0).x)/(2.*PI))-.25*log2(cl)-.35;
vec3 raw=textureLod(uEarth,uv,max(0.,lod)).rgb;
float sea=smoothstep(17.,22.,(raw.b-raw.r)*255.);
vec3 c;
vec2 sl=slope(uRelief,uv,max(0.,lod-.6),.12);
float cz=dot(g,uSun);
if(uRadarStyle<.5){
c=texture(uInks,raw*(16./17.)+.5/17.).rgb;
float ex=clamp(px*6371000./150.,2.5,20.);vec3 up=normalize(vec3(-sl*ex,1.));
float q=.70710678;
float sh=.55*max(0.,dot(up,vec3(-.5,.5,q)))+.225*max(0.,dot(up,vec3(-q,0.,q)))+.225*max(0.,dot(up,vec3(0.,q,q)));
sh=min(1.,sh);
c*=mix(1.,sea>.5?.82+.18*sh/.8:.58+.5*sh,uRelief1);
if(sea<.5){float dk=(1.-sh)*.22;c=mix(c,uDusk,dk*uRelief1);c=mix(c,vec3(1.,.97,.89),max(0.,sh-.72)*.45*uRelief1);}
float day=1.;
if(uDaylight>0.){
vec3 e=normalize(vec3(-g.y,g.x,0.)+1e-6),no=cross(g,e);
vec3 rough=normalize(g-(e*sl.x+no*sl.y)*ex*.4*(1.-sea*.75));
float alt=degrees(asin(clamp(mix(cz,dot(rough,uSun),.7*uRelief1),-1.,1.)));
alt=min(alt,degrees(asin(clamp(cz,-1.,1.)))+7.);
float t=sat((alt+9.)/12.);day=t*t*(3.-2.*t);
day=mix(1.,day,uDaylight);
}
float cloud=0.,shadow=0.;
if(uCloud>0.){float cL=max(0.,lod-2.);cloud=cloudAt(uv,g,cL);
vec3 e=normalize(vec3(-g.y,g.x,0.)+1e-6),no=cross(g,e);vec2 to=vec2(dot(uSun,e),dot(uSun,no));to/=max(length(to),.2);
vec2 st=vec2(to.x/(2.*PI*cl),-to.y/PI)*.006;
float c2=cloudAt(uv+st,g,cL);shadow=c2*.42;
float body=sat(.72+(cloud-c2)*1.5+.28*cloud);
// low sun reddens the tops along the terminator
float low=uDaylight*exp(-pow((cz-.02)/.055,2.));
vec3 dayInk=uCloudDay*mix(vec3(body),vec3(1.02,.8,.66)*body,low*.6);
vec3 night=mix(uNight,vec3(1),day);
c*=night;c*=1.-shadow*day*uCloud*(1.-cloud);
float li=textureLod(uLights,uv,max(0.,lod-2.)).r;c+=uCity*pow(li,.72)*(1.-day)*(1.-cloud*.75)*1.15;
c=mix(c,mix(uCloudNight*.55,dayInk,day),cloud*uCloud*.94);
}else{c*=mix(uNight,vec3(1),day);
float li=textureLod(uLights,uv,max(0.,lod-2.)).r;c+=uCity*pow(li,.72)*(1.-day)*1.15;}
// the sun on the water, and the air toward the limb
if(uDaylight>0.){vec3 hv=normalize(sv+vec3(0,0,1));c+=vec3(1.,.93,.8)*pow(max(0.,dot(n,hv)),110.)*.32*sea*day*(1.-cloud*uCloud);}
float rim=pow(1.-z,3.2);c=mix(c,uAir*1.25,rim*.72*mix(.12,1.,day));
}else{
c=mix(uLand,uSea,sea);
if(uTemp1>0.){vec3 w=vec3(uv,0.);float t=mix(textureLod(uTemp,vec3(uv,uRainAt.x),0.).r,textureLod(uTemp,vec3(uv,uRainAt.y),0.).r,uRainAt.z);
float f=(t*255./2.125-65.)*1.8+32.;c=mix(c,texture(uTempInk,vec2((f+40.)/155.,.5)).rgb,(.62-.12*sea)*uTemp1);}
if(uRain1>0.){float m=mix(textureLod(uRain,vec3(uv,uRainAt.x),0.).r,textureLod(uRain,vec3(uv,uRainAt.y),0.).r,uRainAt.z);
float w=smoothstep(.3,.7,mix(textureLod(uSnow,vec3(uv,uRainAt.x),0.).r,textureLod(uSnow,vec3(uv,uRainAt.y),0.).r,uRainAt.z));
float mm=16.*m*m;vec4 k=rainInk(23.+16.*log2(max(mm,1e-4))/log2(10.)+w*6.,w);c=mix(c,k.rgb,k.a*smoothstep(.04,.08,m)*uRain1);}
if(uRadar1>0.){vec2 q=vec2((degrees(ll.x)+130.)/70.,(55.-degrees(ll.y))/35.);
if(all(greaterThan(q,vec2(.001)))&&all(lessThan(q,vec2(.999)))){float k=textureLod(uRadar,vec3(q,uRadarFrame),0.).r*255./9.;
vec4 i=rainInk(5.+(k-1.)*2.5,0.);c=mix(c,i.rgb,i.a*step(.5,k)*uRadar1);}}
c=mix(c,uBg,pow(1.-z,2.)*.6);
}
o=vec4(mix(sky,c,edge),1);}`);

const MOON = `
uniform sampler2D uFace,uGround;uniform mat3 uMoonMap;uniform vec3 uMoonSun,uMoonEarth,uMoonLit,uMoonNight;
uniform float uContrast,uShine,uMoonDusk,uMoonRough;
vec3 moonInk(vec2 q,float R){float r2=min(dot(q,q),.9999),z=sqrt(1.-r2);vec3 n=vec3(q,z),m=uMoonMap*n;
vec2 ll=lonlat(m),uv=uvOf(ll);float lod=max(0.,log2(4096./(2.*PI*R*max(z,.2))));
vec3 e=normalize(vec3(-m.y,m.x,0.)+1e-6),no=cross(m,e),s=uMoonMap*uMoonSun;
vec2 sl=slope(uGround,uv,lod,.6);vec3 h=normalize(m-(e*sl.x+no*sl.y)*uMoonRough);
float d0=dot(m,s),d=mix(d0,dot(h,s),.85);
float lit=d>0.?pow(min(1.,2.*d/(d+z*.9+.02)),.65):0.;lit*=smoothstep(-.045,.05,d0);
float shade=.18*r2+1.-textureLod(uFace,uv,lod).r;vec3 day=uMoonLit*(1.-min(.62,shade*uContrast));
day*=1.-uMoonDusk*exp(-max(0.,d0)/.12);
float glow=uShine*max(0.,dot(n,uMoonEarth));
return mix(mix(uMoonNight,day,glow),day,lit);}
`;

export const moon = new Program(COMMON + MOON + `
uniform vec2 uC;uniform float uR;uniform vec3 uBg,uGlow;uniform float uHalo;uniform float uClear;
void main(){vec2 d=(at()-uC)/uR;d.y=-d.y;float r=length(d);vec3 c=uBg;float a=1.;
float h=max(0.,r-1.);c=mix(c,uGlow,uHalo*(.55*exp(-h*5.)+.45*exp(-h*1.6)));
float e=sat((1.-r)*uR+.5);if(e>0.)c=mix(c,moonInk(d*min(1.,.9995/max(r,1e-4)),uR),e);else if(uClear>.5)discard;
o=vec4(c,1);}`);

export const sky = new Program(COMMON + MOON + `
uniform vec2 uC;uniform float uF;uniform mat3 uCam,uCat;uniform sampler2D uMilk;
uniform vec3 uZenith,uNear,uFar,uNightInk,uHaze,uGroundInk,uMilky,uSunGlow,uSunVec,uMoonVec;
uniform vec4 uAir4; // height of the glow, brightness, murk, darkness
uniform vec2 uSunAz;uniform vec3 uSunAt,uMoonAt;uniform float uMoonHalo,uMoonOn;uniform vec3 uMoonGlow;
uniform vec4 uMoonUp;
void main(){vec2 p=(at()-uC)/(2.*uF);p.y=-p.y;float q=dot(p,p),k=1.+q;
vec3 v=vec3(2.*p,1.-q)/k,g=v*uCam; // camera to the horizon's frame
float up=g.z,edge=up*uF*k;
float s=length(g.xy)>1e-4?dot(normalize(g.xy),uSunAz):1.;float w=pow((1.+s)*.5,4.);
vec3 hor=mix(uFar,uNear,w);
vec3 earth=uGroundInk;earth=mix(earth,mix(uFar,uNear,.5)*.4,uAir4.y);
earth*=1.-.35*min(1.,degrees(max(0.,-up))/25.);
if(edge<-.5){o=vec4(earth,1);return;}
float alt=degrees(asin(clamp(up,0.,1.)));
float f=exp(-alt/uAir4.x);vec3 c=mix(uZenith,hor,f);c=mix(uNightInk,c,uAir4.y+(1.-uAir4.y)*f);
c=mix(c,uHaze,.24*uAir4.z*exp(-alt/9.));
if(uAir4.w>0.){vec3 j=g*uCat;vec2 ll=lonlat(j);
float m=textureLod(uMilk,vec2(.5-ll.x/(2.*PI),.5-ll.y/PI),0.).r;
c=mix(c,uMilky,.52*uAir4.w*max(0.,m-.02)*min(1.,alt/14.));}
if(uSunAt.z>0.){float r=length(at()-uSunAt.xy);
float sig=max(10.*uDpr,uSunAt.z*6.)*.5;c=mix(c,uSunGlow,.9*uMoonUp.w*exp(-.5*pow(r/sig,2.)));
c=mix(c,vec3(1.),sat(uSunAt.z-r+.5)*step(-.02,uSunVec.z));}
if(uMoonOn>0.){vec2 t=at()-uMoonAt.xy;t.y=-t.y;float R=uMoonAt.z,r=length(t)/R;
c=mix(c,uMoonGlow,uMoonHalo*exp(-max(0.,r-1.)*1.1));
float e=sat((1.-r)*R+.5);if(e>0.){vec3 ink=moonInk(t/R*min(1.,.9995/max(r,1e-4)),R);
c=mix(c,max(ink,c*uMoonUp.z),e);}}
o=vec4(mix(earth,c,sat(edge+.5)),1);}`);

export const day = new Program(COMMON + `
uniform float uHy,uFocal,uBright,uSigX,uSigY,uAmb;uniform vec2 uSunXY;uniform vec3 uZenith,uNear,uFar,uNightInk,uSunInk;
uniform float uSunR;
void main(){vec2 p=at();vec3 c=uNightInk;float dx=p.x-uSunXY.x;
if(p.y<uHy){float h=exp(-.5*pow(dx/uSigX,2.));vec3 hor=mix(uFar,uNear,h);float v=(uHy-p.y)/uHy;
vec3 k=mix(hor,uZenith,pow(v,.65));float i=uBright*max(uAmb,h)*exp(-.5*pow((p.y-uFocal)/uSigY,2.));c=mix(c,k,sat(i));}
float r=length(p-uSunXY);c=mix(c,uSunInk,(.35+.6*uBright)*exp(-.5*pow(r/(uSunR*2.4),2.)));c=mix(c,uSunInk,.35*exp(-r/(uSunR*7.))*uBright);
c=mix(c,vec3(1),sat(uSunR*.62-r+.5));o=vec4(c,1);}`);

export const year = new Program(COMMON + `
uniform sampler2D uDays,uDial;uniform float uN,uLat;uniform vec3 uSunInk;uniform vec3 uSunXY;
void main(){vec2 p=at();float d=clamp(p.x/uRect.z*uN-.5,0.,uN-1.);
vec4 a=texelFetch(uDays,ivec2(int(d),0),0),b=texelFetch(uDays,ivec2(min(int(d)+1,int(uN)-1),0),0),m=mix(a,b,fract(d));
float h=p.y/uRect.w*24.,H=radians((h-m.y)*15.);
float alt=degrees(asin(clamp(sin(uLat)*sin(m.x)+cos(uLat)*cos(m.x)*cos(H),-1.,1.)));
vec3 c=texture(uDial,vec2((alt+18.)/108.,.5)).rgb;
float r=length(p-uSunXY.xy);c=mix(c,uSunInk,.85*exp(-.5*pow(r/(uSunXY.z*2.4),2.)));c=mix(c,vec3(1),sat(uSunXY.z*.6-r+.5));
o=vec4(c,1);}`);

/** A table of values, 0 to 1, through a ramp: rows down, columns across. */
export const table = new Program(COMMON + `
uniform sampler2D uData,uInk;uniform vec2 uN;uniform vec3 uBg;uniform float uGap;
void main(){vec2 p=at()/uRect.zw*uN;float row=floor(p.y);float x=clamp(p.x-.5,0.,uN.x-1.);
vec2 a=texelFetch(uData,ivec2(int(x),int(row)),0).rg,b=texelFetch(uData,ivec2(min(int(x)+1,int(uN.x)-1),int(row)),0).rg;
vec2 v=mix(a,b,fract(x));vec3 c=texture(uInk,vec2(v.x,.5)).rgb;c=mix(uBg,c,v.y);
float f=fract(p.y)*uRect.w/uN.y;c=mix(uBg,c,uGap>0.?sat(f/uGap):1.);o=vec4(c,1);}`);

/** Lines on the sphere, given as unit vectors. */
export const globeLines = new Program(`#version 300 es
precision highp float;in float vz;out vec4 o;uniform vec4 uInk;void main(){if(vz<.02)discard;float a=uInk.a*smoothstep(.02,.35,vz);o=vec4(uInk.rgb*a,a);}`,
`#version 300 es
layout(location=0)in vec3 p;uniform mat3 uGeo;uniform vec2 uC;uniform float uR;uniform vec4 uBox;out float vz;
void main(){vec3 v=p*uGeo;vz=v.z;vec2 s=uC+vec2(v.x,-v.y)*uR;gl_Position=vec4(s.x/uBox.x*2.-1.,1.-s.y/uBox.y*2.,0,1);}`, false);

/** Lines in the sky, J2000 unit vectors, cut at the horizon. */
export const skyLines = new Program(`#version 300 es
precision highp float;in float up;in float vz;out vec4 o;uniform vec4 uInk;void main(){if(up<.0||vz<-.8)discard;o=vec4(uInk.rgb*uInk.a,uInk.a);}`,
`#version 300 es
layout(location=0)in vec3 p;uniform mat3 uCat,uCam;uniform vec2 uC;uniform float uF;uniform vec4 uBox;out float up;out float vz;
void main(){vec3 h=uCat*p,v=uCam*h;up=h.z;vz=v.z;float k=2.*uF/max(.05,1.+v.z);vec2 s=uC+vec2(v.x,-v.y)*k;
gl_Position=vec4(s.x/uBox.x*2.-1.,1.-s.y/uBox.y*2.,v.z<-.9?2.:0.,1);}`, false);

/** Plain coloured lines and points in a tile's own pixels. */
export const inked = new Program(`#version 300 es
precision highp float;in vec4 c;out vec4 o;void main(){o=vec4(c.rgb*c.a,c.a);}`,
`#version 300 es
layout(location=0)in vec2 p;layout(location=1)in vec4 k;uniform vec4 uBox;out vec4 c;
void main(){c=k;gl_Position=vec4(p.x/uBox.x*2.-1.,1.-p.y/uBox.y*2.,0,1);}`, false);

export const starPoints = new Program(`#version 300 es
precision highp float;in vec4 c;in float s;out vec4 o;void main(){float r=length(gl_PointCoord-.5)*s;
float q=r*r/(s*s),core=exp(-q*34.),halo=s>7.?exp(-q*13.)*.3:0.;float a=min(1.,core+halo)*c.a;o=vec4(mix(c.rgb,vec3(1),core*.35)*a,a);}`,
`#version 300 es
layout(location=0)in vec3 p;layout(location=1)in vec4 k;uniform vec4 uBox;out vec4 c;out float s;
void main(){c=k;s=p.z;gl_PointSize=p.z;gl_Position=vec4(p.x/uBox.x*2.-1.,1.-p.y/uBox.y*2.,0,1);}`, false);
