/**
 * Plugin Expo : embarque le jeu web (racine du dépôt) dans l'app native.
 *
 * - iOS     : copie dans ios/<Projet>/web.bundle et l'ajoute aux ressources Xcode
 *             -> lu par la WebView via <bundle de l'app>/web.bundle/index.html
 * - Android : copie dans android/app/src/main/assets/web
 *             -> lu via file:///android_asset/web/index.html
 *
 * Les fichiers sont copiés à chaque `expo prebuild` (donc à chaque build EAS),
 * il n'y a rien à dupliquer à la main : la source reste index.html, *.js et assets/ à la racine.
 */
const fs = require('fs');
const path = require('path');
const {
  withDangerousMod,
  withXcodeProject,
  IOSConfig,
} = require('expo/config-plugins');

// Ce qui compose le jeu web (relatif à la racine du dépôt)
const WEB_FILES = ['index.html', 'texts.js', 'objects.js', 'patches.js'];
const WEB_DIRS = ['assets'];
const IOS_FOLDER = 'web.bundle';

function webRoot(projectRoot) {
  return path.resolve(projectRoot, '..');
}

function copyWeb(projectRoot, dest) {
  const src = webRoot(projectRoot);
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(dest, { recursive: true });
  for (const f of WEB_FILES) {
    const p = path.join(src, f);
    if (!fs.existsSync(p)) throw new Error(`[withWebGame] fichier manquant : ${p}`);
    fs.copyFileSync(p, path.join(dest, f));
  }
  for (const d of WEB_DIRS) {
    fs.cpSync(path.join(src, d), path.join(dest, d), {
      recursive: true,
      filter: (s) => !path.basename(s).startsWith('.'),
    });
  }
}

const withWebGameIOS = (config) => {
  config = withDangerousMod(config, [
    'ios',
    async (cfg) => {
      const name = IOSConfig.XcodeUtils.getProjectName(cfg.modRequest.projectRoot);
      copyWeb(cfg.modRequest.projectRoot, path.join(cfg.modRequest.platformProjectRoot, name, IOS_FOLDER));
      return cfg;
    },
  ]);
  config = withXcodeProject(config, (cfg) => {
    const name = IOSConfig.XcodeUtils.getProjectName(cfg.modRequest.projectRoot);
    const filepath = `${name}/${IOS_FOLDER}`;
    if (!cfg.modResults.hasFile(filepath)) {
      cfg.modResults = IOSConfig.XcodeUtils.addResourceFileToGroup({
        filepath,
        groupName: name,
        isBuildFile: true,
        project: cfg.modResults,
      });
    }
    return cfg;
  });
  return config;
};

const withWebGameAndroid = (config) =>
  withDangerousMod(config, [
    'android',
    async (cfg) => {
      copyWeb(
        cfg.modRequest.projectRoot,
        path.join(cfg.modRequest.platformProjectRoot, 'app', 'src', 'main', 'assets', 'web')
      );
      return cfg;
    },
  ]);

module.exports = (config) => withWebGameAndroid(withWebGameIOS(config));
