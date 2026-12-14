const copyButton = document.getElementById('copy-citation');
const citation = document.getElementById('citation');
const copyStatus = document.getElementById('copy-status');
let resetTimer;

copyButton.addEventListener('click', async () => {
  clearTimeout(resetTimer);
  try {
    await navigator.clipboard.writeText(citation.textContent);
    copyButton.textContent = 'Copied!';
    copyStatus.textContent = 'BibTeX citation copied.';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(citation);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    copyButton.textContent = 'Press Ctrl/Cmd+C';
    copyStatus.textContent = 'Citation selected. Use your copy shortcut.';
  }
  resetTimer = setTimeout(() => {
    copyButton.textContent = 'Copy';
    copyStatus.textContent = '';
  }, 3000);
});
