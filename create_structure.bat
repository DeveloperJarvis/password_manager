@echo off

REM Root directory
@REM set ROOT=log_pattern_detection_tool
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\auth"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\crypto"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\exceptions"
call :create_folder "%ROOT%\key_management"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\observability"
call :create_folder "%ROOT%\session"
call :create_folder "%ROOT%\storage"
call :create_folder "%ROOT%\tests"
call :create_folder "%ROOT%\utils"
call :create_folder "%ROOT%\vault"
call :create_folder "%ROOT%\tests\integration"
call :create_folder "%ROOT%\tests\security"
call :create_folder "%ROOT%\tests\unit"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\main.py"
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\auth\__init__.py"
call :create_py_file "%ROOT%\auth\authenticator.py"
call :create_py_file "%ROOT%\auth\rate_limiter.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\config.py"

call :create_py_file "%ROOT%\crypto\__init__.py"
call :create_py_file "%ROOT%\crypto\encryption.py"
call :create_py_file "%ROOT%\crypto\integrity.py"
call :create_py_file "%ROOT%\crypto\key_derivation.py"
call :create_py_file "%ROOT%\crypto\random.py"

call :create_py_file "%ROOT%\examples\__init__.py"
call :create_py_file "%ROOT%\examples\backup_and_resotre.py"
call :create_py_file "%ROOT%\examples\basic_usage.py"
call :create_py_file "%ROOT%\examples\create_vault.py"
call :create_py_file "%ROOT%\examples\delete_password.py"
call :create_py_file "%ROOT%\examples\master_password_flow.py"
call :create_py_file "%ROOT%\examples\retrieve_password.py"
call :create_py_file "%ROOT%\examples\session_timeout.py"
call :create_py_file "%ROOT%\examples\store_password.py"
call :create_py_file "%ROOT%\examples\update_password.py"

call :create_py_file "%ROOT%\exceptions\__init__.py"
call :create_py_file "%ROOT%\exceptions\auth_errors.py"
call :create_py_file "%ROOT%\exceptions\crypto_errors.py"
call :create_py_file "%ROOT%\exceptions\vault_errors.py"

call :create_py_file "%ROOT%\key_management\__init__.py"
call :create_py_file "%ROOT%\key_management\key_rotation.py"
call :create_py_file "%ROOT%\key_management\key_store.py"
call :create_py_file "%ROOT%\key_management\master_key.py"

call :create_py_file "%ROOT%\observability\__init__.py"
call :create_py_file "%ROOT%\observability\audit_log.py"
call :create_py_file "%ROOT%\observability\metrics.py"

call :create_py_file "%ROOT%\session\__init__.py"
call :create_py_file "%ROOT%\session\session_manager.py"
call :create_py_file "%ROOT%\session\timeout.py"

call :create_py_file "%ROOT%\storage\__init__.py"
call :create_py_file "%ROOT%\storage\backend.py"
call :create_py_file "%ROOT%\storage\metadata.py"
call :create_py_file "%ROOT%\storage\secure_file.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\integration\__init__.py"
call :create_py_file "%ROOT%\tests\integration\test_full_flow.py"
call :create_py_file "%ROOT%\tests\security\__init__.py"
call :create_py_file "%ROOT%\tests\security\test_bruteforce_protection.py"
call :create_py_file "%ROOT%\tests\security\test_tamper_detection.py"
call :create_py_file "%ROOT%\tests\unit\__init__.py"
call :create_py_file "%ROOT%\tests\unit\test_auth.py"
call :create_py_file "%ROOT%\tests\unit\test_crypto.py"
call :create_py_file "%ROOT%\tests\unit\test_storage.py"
call :create_py_file "%ROOT%\tests\unit\test_vault.py"

call :create_py_file "%ROOT%\utils\__init__.py"
call :create_py_file "%ROOT%\utils\constants.py"
call :create_py_file "%ROOT%\utils\memory.py"
call :create_py_file "%ROOT%\utils\validation.py"

call :create_py_file "%ROOT%\vault\__init__.py"
call :create_py_file "%ROOT%\vault\entry.py"
call :create_py_file "%ROOT%\vault\search.py"
call :create_py_file "%ROOT%\vault\vault_manager.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\docs\cryptography.md"
call :create_file "%ROOT%\docs\threat_model.md"

call :create_file "%ROOT%\logs\password_manager.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Password Manager Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Password Manager - Securely store and retrieve encrypted passwords
echo #       Skills: cryptography, security best practices
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b