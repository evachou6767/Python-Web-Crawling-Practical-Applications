@echo off
setlocal
set "PATH=%~dp0nodejs;%~dp0npm-global;%PATH%"
set "npm_config_prefix=%~dp0npm-global"
set "npm_config_cache=%~dp0npm-global\.npm-cache"
call "%~dp0nodejs\npm.cmd" %*
