const gulp = require('gulp');

// Importa o módulo gulp-sass para compilação de arquivos Sass
const sass = require('gulp-sass')(require('sass'));

// Importa o módulo gulp-autoprefixer para adicionar automaticamente prefixos de navegador aos estilos
const autoprefixer = require('gulp-autoprefixer');

// Importa o módulo browser-sync para criação de servidor local e recarregamento automático do navegador
const browserSync = require('browser-sync').create();

// Importa o módulo gulp-concat para concatenar arquivos JavaScript
const concat = require('gulp-concat');

// Importa o módulo gulp-babel para transpilação de código JavaScript para uma versão mais antiga
const babel = require('gulp-babel');

// Importa o módulo gulp-uglify para minificação de código JavaScript
const uglily = require('gulp-uglify');

// Define os caminhos dos arquivos de estilos, scripts e servidor
const paths = {
    styles: {
      src: 'src/sass/**/*.scss',
      dest: 'public/styles/'
    },
    scripts: {
        src: 'src/js/**/*.js',
        dest: 'public/scripts/'
    },
    server: {
        base: './',
    },
};

// Função para compilar arquivos Sass, adicionar prefixos e recarregar o navegador
function buildStyles() {
    return gulp.src(paths.styles.src)
    .pipe(sass({outputStyle : 'compressed'}))
    .pipe(autoprefixer({
        overrideBrowserslist: ['last 2 versions'],
        cascade: false
    }))
    .pipe(gulp.dest(paths.styles.dest))
    .pipe(browserSync.stream());
}
gulp.task('sass', buildStyles);

// Função para concatenar, transpilar e minificar arquivos JavaScript
function buildScripts() {
    return gulp.src(paths.scripts.src)
    .pipe(concat('main.js'))
    .pipe(babel({
        presets: ['@babel/env']
    }))
    .pipe(uglily())
    .pipe(gulp.dest(paths.scripts.dest))
    .pipe(browserSync.stream());
}
gulp.task('scripts', buildScripts);

// Função para iniciar o servidor local com recarregamento automático
function browser() {
    browserSync.init({
        server: {
            baseDir: paths.server.base,
        }
    })
}
gulp.task('browser-sync', browser);

// Função para observar alterações nos arquivos e executar tarefas correspondentes
function watch() {
    gulp.watch(paths.styles.src, buildStyles);
    gulp.watch(paths.scripts.src, buildScripts);

    gulp.watch('*.html').on('change', browserSync.reload);
}
gulp.task('watch', watch);

// Tarefa padrão que executa as tarefas 'watch', 'browser-sync', 'sass', 'scripts' em paralelo
gulp.task('default', gulp.parallel('watch', 'browser-sync', 'sass', 'scripts'));
