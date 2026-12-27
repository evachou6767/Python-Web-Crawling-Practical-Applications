@echo off
setlocal
set "PATH=%~dp0nodejs;%~dp0npm-global;%PATH%"
call "%~dp0npm-global\wrangler.cmd" %*
