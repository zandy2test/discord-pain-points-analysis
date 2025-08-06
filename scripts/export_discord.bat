@echo off
echo ========================================
echo Discord Chat Export Script
echo ========================================
echo.

set TOKEN_FILE=discord_token.txt
set /p TOKEN=<%TOKEN_FILE%

echo Step 1: Finding channel ID for #claude-code...
echo Please run this command first to list all channels and find the ID:
echo.
echo tools\DiscordChatExporter\DiscordChatExporter.Cli.exe channels -t "%TOKEN%" ^> channels_list.txt
echo.
echo Then look for #claude-code in the Claude Developers server
echo.
pause
