import asyncio
from playwright.async_api import async_playwright
D='/root/bloco/andar13/3d'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
        for name,(w,h,v) in {'thumb_v':(1080,1920,1),'thumb_h':(1280,720,0)}.items():
            pg=await b.new_page(viewport={'width':w,'height':h})
            async def route(r):
                u=r.request.url
                if 'three@0.160.0/' in u: await r.fulfill(path=D+'/node_modules/three/'+u.split('three@0.160.0/')[1],content_type='application/javascript')
                else: await r.continue_()
            await pg.route('**/*',route)
            await pg.goto('file://'+D+'/scene.html'); await pg.wait_for_function('window.READY===true',timeout=60000)
            await pg.evaluate(f"""()=>{{const E=__ext;window.THUMB_H={v};E.renderer.setSize({w},{h});E.composer.setSize({w},{h});E.camera.aspect={w}/{h};
              document.querySelectorAll('canvas').forEach(c=>{{c.style.width='{w}px';c.style.height='{h}px';}});document.body.style.width='{w}px';document.body.style.height='{h}px';
              E.ov.style.display='none';renderAt(100.5);E.camera.aspect={w}/{h};E.camera.updateProjectionMatrix();E.composer.render();}}""")
            await pg.screenshot(path=f'{name}_raw.png',clip={'x':0,'y':0,'width':w,'height':h})
        await b.close()
asyncio.run(main())
