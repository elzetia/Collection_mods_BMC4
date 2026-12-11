@echo off
chcp 65001 >nul
setlocal EnableExtensions
title Mise à jour BMC4

rem Met à jour les ajouts BMC4 du serveur (mods maison, traduction, recettes) dans l'instance CurseForge,
rem comme Prism le fait tout seul avant chaque lancement. À lancer avant de jouer.

set "PACK=https://raw.githubusercontent.com/elzetia/Collection_mods_BMC4/main/pack.toml"
set "BOOTSTRAP=https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar"

echo.
echo  Mise à jour des ajouts BMC4 (mods maison, traduction, recettes)
echo  ----------------------------------------------------------------
echo.

rem 1. Le dossier de l'instance : celui où est ce fichier s'il contient "mods",
rem    sinon l'instance BMC4 du dossier CurseForge habituel.
set "INST="
if exist "%~dp0mods\" set "INST=%~dp0"
if not defined INST for /d %%D in ("%USERPROFILE%\curseforge\minecraft\Instances\*BMC4*") do set "INST=%%~fD"
if not defined INST goto :pas_d_instance
if "%INST:~-1%"=="\" set "INST=%INST:~0,-1%"
if not exist "%INST%\mods\" goto :pas_d_instance
echo  Instance : %INST%

rem 2. Java : celui que CurseForge a installé pour Minecraft, sinon celui de Windows.
set "JAVA="
for /d %%J in ("%INST%\..\..\Install\java\*") do if exist "%%~fJ\bin\java.exe" set "JAVA=%%~fJ\bin\java.exe"
if not defined JAVA for /f "delims=" %%J in ('where java 2^>nul') do if not defined JAVA set "JAVA=%%J"
if not defined JAVA goto :pas_de_java

rem 3. L'outil de mise à jour (packwiz), téléchargé une seule fois.
if exist "%INST%\packwiz-installer-bootstrap.jar" goto :premier_lancement
echo  Téléchargement de l'outil de mise à jour...
curl.exe -fsSL -o "%INST%\packwiz-installer-bootstrap.jar" "%BOOTSTRAP%"
if errorlevel 1 goto :erreur_telechargement

:premier_lancement
rem 4. Tout premier lancement : on retire les mods maison reçus à la main (Discord).
rem    La mise à jour remet les bonnes versions ; deux versions d'un même mod feraient planter le jeu.
if exist "%INST%\packwiz.json" goto :mise_a_jour
echo  Premier lancement : retrait des anciens mods maison reçus à la main...
for %%M in (livrereseau marmitereseau fastrecipebook bmc4_filets atelier-des-golems journalbmc) do del /q "%INST%\mods\%%M-*.jar" 2>nul

:mise_a_jour
echo  Vérification du pack...
echo.
pushd "%INST%"
"%JAVA%" -jar packwiz-installer-bootstrap.jar -g -s client "%PACK%"
set "CODE=%ERRORLEVEL%"
popd
if not "%CODE%"=="0" goto :erreur_mise_a_jour
echo.
echo  C'est à jour ! Tu peux lancer BMC4 depuis CurseForge.
"%SystemRoot%\System32\timeout.exe" /t 6 >nul
exit /b 0

:pas_d_instance
echo  Je ne trouve pas ton instance BMC4.
echo  Dans CurseForge : clic sur les trois points de BMC4, puis "Ouvrir le dossier".
echo  Mets ce fichier dans ce dossier, puis lance-le depuis là.
goto :fin_erreur

:pas_de_java
echo  Je ne trouve pas Java. Lance BMC4 une fois depuis CurseForge, puis réessaie.
goto :fin_erreur

:erreur_telechargement
del /q "%INST%\packwiz-installer-bootstrap.jar" 2>nul
echo  Le téléchargement a échoué. Vérifie ta connexion internet, puis réessaie.
goto :fin_erreur

:erreur_mise_a_jour
echo.
echo  La mise à jour a échoué (code %CODE%). Envoie une capture de cette fenêtre.

:fin_erreur
echo.
pause
exit /b 1
