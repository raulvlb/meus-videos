import asyncio, sys, json, subprocess, time, os
from playwright.async_api import async_playwright
D='/root/bloco/andar13/3d'
async def page_open(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    errs=[];pg.on('pageerror',lambda e: errs.append(str(e)));pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    async def route(r):
        u=r.request.url
        if 'three@0.160.0/' in u: await r.fulfill(path=D+'/node_modules/three/'+u.split('three@0.160.0/')[1],content_type='application/javascript')
        else: await r.continue_()
    await pg.route('**/*',route)
    await pg.goto('file://'+D+'/scene.html')
    await pg.wait_for_function('window.READY===true',timeout=60000)
    return b,pg,errs
async def main():
    mode=sys.argv[1]
    async with async_playwright() as p:
        b,pg,errs=await page_open(p)
        if mode=='still':
            os.makedirs('stills',exist_ok=True)
            for a in sys.argv[2:]:
                T=float(a); await pg.evaluate(f'renderAt({T})')
                await pg.screenshot(path=f'stills/s_{T:06.2f}.jpg',type='jpeg',quality=85)
        elif mode=='clip':
            cb=json.load(open('clips.json')); ci=int(sys.argv[2]); fps=30
            f0,f1=round(cb[ci]*fps),round(cb[ci+1]*fps)
            if len(sys.argv)>3: f1=min(f1,f0+int(sys.argv[3]))
            out=f'clip{ci}.mp4'; tmp=f'clip{ci}.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
            t0=time.time()
            for f in range(f0,f1):
                await pg.evaluate(f'renderAt({f/fps})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); ff.wait(); os.replace(tmp,out)
            print(f'clip{ci}: {f1-f0} quadros em {time.time()-t0:.1f}s ({(time.time()-t0)/(f1-f0):.2f}s/q)')
        print('ERR:',errs[:8])
        await b.close()
asyncio.run(main())
