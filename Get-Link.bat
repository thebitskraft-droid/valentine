@echo off
echo Starting Deployment Process...
echo.
echo ---------------------------------------------------
echo       VALENTINE'S DAY SITE - GET YOUR LINK
echo ---------------------------------------------------
echo.
echo I am opening 2 windows for you:
echo.
echo 1. The Website Uploader (Netlify Drop) - Check your Browser!
echo 2. The Folder with your files - Check your Taskbar!
echo.
echo INSTRUCTIONS:
echo 1. Select the folder "valentine.html" that opened.
echo 2. DRAG it into the browser window that says "Drag and drop your site folder here".
echo 3. Wait 10 seconds.
echo 4. Click the link it gives you!
echo 5. IMPORTANT: Sign Up for free to keep the link PERMANENT.
echo.
echo Opening windows now...
timeout /t 3

:: Open Browser to Netlify Drop
start https://app.netlify.com/drop

:: Open the Folder Selection
%SystemRoot%\explorer.exe /select, "c:\Users\AshuDhakal\Desktop\valentine.html"

echo.
echo Done! Drag the highlighted folder to the browser.
echo.
pause
