'use strict';
const menu = document.querySelector('.mobile-menu');
document.addEventListener('click', event => {
  if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});
menu.addEventListener('focusout', event => {
  if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
});

const stage = document.querySelector('.arena');
const canMove = matchMedia('(pointer: fine) and (prefers-reduced-motion: no-preference)');
stage.addEventListener('pointermove', event => {
  if (!canMove.matches) return;
  const box = stage.getBoundingClientRect();
  stage.style.setProperty('--x', ((event.clientX - box.left) / box.width - .5) * 16 + 'px');
  stage.style.setProperty('--y', ((event.clientY - box.top) / box.height - .5) * 12 + 'px');
});
stage.addEventListener('pointerleave', () => {
  stage.style.removeProperty('--x');
  stage.style.removeProperty('--y');
});

const dialog = document.querySelector('#video-dialog');
const video = document.querySelector('#game-video');
let videoTrigger;
document.querySelectorAll('[data-watch]').forEach(trigger => trigger.addEventListener('click', event => {
  if (typeof dialog?.showModal !== 'function') return;
  event.preventDefault();
  videoTrigger = trigger;
  dialog.showModal();
  document.body.style.overflow = 'hidden';
  video.play().catch(() => {});
}));
document.querySelector('.close-video').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => {
  const box = dialog.getBoundingClientRect();
  if (event.target === dialog && (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom)) dialog.close();
});
dialog.addEventListener('close', () => {
  video.pause();
  document.body.style.overflow = '';
  videoTrigger?.focus();
});
