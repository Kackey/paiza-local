/* paiza-local ブックマークレット
 * 開いている問題ページから問題名と入出力例を抜き出し、JSONでクリップボードにコピーする。
 * サーバーへの送信は一切しない。pztool bookmarklet で javascript: 形式に変換して使う。
 */
(function () {
  var heading = document.querySelector('.d-problem-content__problem-title');
  var title = (heading ? heading.textContent : document.title.split('|')[0]).trim();
  var samples = [];
  var blocks = document.querySelectorAll('.sample-content');
  for (var i = 0; i < blocks.length; i++) {
    var t = blocks[i].querySelector('.sample-content__title');
    var c = blocks[i].querySelector('pre code') || blocks[i].querySelector('pre');
    if (t && c) {
      samples.push({ title: t.textContent.trim(), body: c.textContent });
    }
  }
  if (samples.length === 0) {
    alert('paiza-local: 入出力例が見つかりませんでした。問題ページで実行してください。');
    return;
  }
  var cases = samples.filter(function (s) { return s.title.indexOf('入力例') === 0; }).length;
  var json = JSON.stringify({ source: 'paiza-local', url: location.href, title: title, samples: samples });
  var done = function () {
    alert('paiza-local: 「' + title + '」の入出力例をコピーしました（' + cases + ' 件）。VSCodeで「paiza: import」を実行してください。');
  };
  var fallback = function () {
    var ta = document.createElement('textarea');
    ta.value = json;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
    done();
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(json).then(done, fallback);
  } else {
    fallback();
  }
})();
