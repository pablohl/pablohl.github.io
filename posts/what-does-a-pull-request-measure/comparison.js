const get = id => document.getElementById(id);
function update() {
  const parts = Number(get('parts').value);
  const events = Number(get('events').value);
  const rate = events * 100 / parts;
  const change = (rate - 200) / 2;
  const format = n => n.toLocaleString('en', {maximumFractionDigits: 1});
  const values = { count: parts, total: events, merged: parts * 100, incidents: events, rate };
  for (const [id, value] of Object.entries(values)) get(id).textContent = format(value);
  get('pieces').style.setProperty('--n', parts);
  // Both series share a fixed 0–5× scale, with the baseline at y=80.
  const percent = n => (n > 0 ? '+' : '') + format(n) + '%';
  get('orange').setAttribute('y2', 100 - 20 * parts);
  get('blue').setAttribute('y2', 100 - 20 * rate / 200);
  get('volumeChange').textContent = percent((parts - 1) * 100);
  get('rateChange').textContent = percent(change);
  const trend = change === 0 ? 'stayed the same' :
    (change < 0 ? 'fell ' : 'rose ') + format(Math.abs(change)) + '%';
  const count = events === 2 ? 'stayed at 2' : (events < 2 ? 'fell' : 'rose') + ' from 2 to ' + events;
  get('result').textContent = 'The incident rate per PR ' + trend + '. The incident count ' + count + '.';
}
const controls = document.querySelector('.lab .controls');
controls.addEventListener('input', update);
update();
controls.hidden = false;
document.querySelector('.comparison').hidden = false;

function updateApproval() {
  const balance = get('balance').checked;
  const rule = get('rule').value;
  const split = get('splitWork').checked;
  const service = get('service').checked;
  get('work').textContent = split ? 5 : 1;
  get('reads').textContent = balance ? 3 : 2;
  get('exits').textContent = balance ? 2 : 1;
  get('score').textContent = balance ? 7 : 5;
  get('changed').textContent = (balance ? 2 : 0) + (rule === 'new' ? 1 : 0);
  document.querySelectorAll('#approval .extra').forEach(item => item.hidden = !balance);
  const reasons = [];
  if (split) reasons.push('Five PRs still implement one approval.');
  if (service) reasons.push('The internal service still reads the same permissions.');
  if (balance) reasons.push('Fetching and displaying the balance adds one read and one exit.');
  if (rule === 'new') reasons.push('Yesterday the policy allowed self-approval. Today the product must reject it before saving the decision. That revises one write. Both identities are already available.');
  if (rule === 'fix') reasons.push('The policy always required a second approver. The same code now fixes a defect, so the requirement count stays unchanged.');
  get('why').textContent = reasons.join(' ') || 'The decision counts twice because the product receives it and then stores it.';
}
get('options').addEventListener('change', updateApproval);
updateApproval();
get('options').hidden = false;

const scenarios = [
  {review: 4, corrections: 1},
  {review: 8, corrections: 3},
  {review: 9, corrections: 5}
];
const buttons = document.querySelectorAll('.cases button');
function showEffort(index) {
  const {review, corrections} = scenarios[index];
  const total = 5 + review + corrections;
  buttons.forEach((button, i) => button.setAttribute('aria-pressed', i === index));
  get('reviewTime').textContent = review;
  get('fixTime').textContent = corrections;
  get('teamTime').textContent = total;
  get('timeLabel').textContent = total + ' h';
  [5, review, corrections].forEach((hours, i) => {
    get('aiBar').children[i].style.width = hours / 20 * 100 + '%';
  });
  const delta = total - 16;
  const percent = Math.abs(delta) / 16 * 100;
  get('timeResult').textContent = delta === 0
    ? 'No change in team hours (0%). Review and corrections use all 7 hours saved on implementation.'
    : delta < 0
      ? `The team saves ${-delta} hours, using ${percent}% fewer hours overall.`
      : `The team spends ${delta} extra hours, using ${percent}% more hours overall.`;
}
buttons.forEach((button, i) => button.addEventListener('click', () => showEffort(i)));
showEffort(0);
document.querySelector('.cases').hidden = false;
