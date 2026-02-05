import asyncio
from playwright.async_api import async_playwright
import os

async def deploy():
    print("Launching browser (Visible Mode)...")
    async with async_playwright() as p:
        # Launch browser visibly so user can see progress (and it helps with some bot detections)
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        print("Navigating to Netlify Drop...")
        await page.goto("https://app.netlify.com/drop", timeout=60000)
        
        print("Waiting for page to load...")
        # Wait for the text "drag and drop" or the input to ensure page is ready
        # Using a broad timeout
        try:
            await page.wait_for_selector("text=Drag and drop", timeout=30000)
        except:
            print("Warning: 'Drag and drop' text not found, continuing anyway...")
        
        print("Locating upload input...")
        
        # Collect files
        folder_path = r"c:\Users\AshuDhakal\Desktop\valentine.html"
        files_to_upload = []
        
        print(f"Scanning files in {folder_path}...")
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                if "node_modules" in root or ".git" in root:
                    continue
                full_path = os.path.join(root, file)
                files_to_upload.append(full_path)
                
        print(f"Found {len(files_to_upload)} files to upload.")
        
        try:
           # Netlify Drop creates a hidden file input for the drop zone
           # We target any file input on the page
           input_element = await page.query_selector("input[type=file]")
           if input_element:
               print("Input found. Uploading...")
               await input_element.set_input_files(files_to_upload)
               print("Files set. Waiting for processing...")
           else:
               print("ERROR: Could not find file input element!")
               await browser.close()
               return
        except Exception as e:
           print(f"Upload error: {e}")
           
        # Wait for the URL to appear
        print("Waiting for deployment link (up to 90s)...")
        try:
            # Look for the successfully generated link
            # It usually appears in a box or header
            element = await page.wait_for_selector("a[href*='.netlify.app']", timeout=90000)
            if element:
                url = await element.get_attribute("href")
                print("\n===========================================")
                print(f"SUCCESS! Your site is live at: {url}")
                print(f"Rose Day Link: {url}/day1-rose.html")
                print("===========================================\n")
                
                with open("DEPLOYED_URL.txt", "w") as f:
                    f.write(url)
                    
                # Keep browser open for a few seconds so user can see it
                await asyncio.sleep(10)
                    
        except Exception as e:
            print("Could not find the resulting link. Please check the browser window manually.")
            await page.screenshot(path="deploy_fail.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(deploy())
