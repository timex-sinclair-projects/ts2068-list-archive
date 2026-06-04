export const meta = {
  name: 'ts2068-monthly-refresh',
  description: 'Monthly: re-classify >=6-msg threads (full-thread + anchors) and re-summarize all 29 topics',
  phases: [
    { title: 'Reclassify', detail: 'rich batches: whole-thread topics, interest, mid-thread anchors' },
    { title: 'Resummarize', detail: 'one agent per topic, arc-aware syntheses' },
  ],
}

// Run build/make_batches_drift.py first; pass its batch count as args.nbatches.
const NB = (args && args.nbatches) || 0
const ROOT = (args && args.root) || '/Users/david/Downloads/TS2068/main'
const SLUGS = ['ts2068','ts1000-zx81','zx-spectrum','timex-computer-euro','prototypes','cartridges','disk-systems','ts1510','tape-loading','ram','modems-serial','printers','joysticks','modern-interfaces','video-upgrades','repair','hardware-projects','basic','machine-code','cpm','games','utilities','spectrum-emulation','archiving','newsletters','books','meetings','marketplace','other-retro']

const CLS_SCHEMA = {
  type: 'object',
  properties: {
    results: { type: 'array', items: {
      type: 'object',
      properties: {
        tid: { type: 'integer' },
        topics: { type: 'array', items: { type: 'string' } },
        interest: { type: 'integer', description: '0=logistics/noise, 1=normal, 2=high long-term reference value' },
        blurb: { type: 'string' },
        anchors: { type: 'array', items: {
          type: 'object',
          properties: { topic: { type: 'string' }, num: { type: 'integer' } },
          required: ['topic', 'num'] } },
      },
      required: ['tid', 'topics', 'interest', 'blurb', 'anchors'] } },
  },
  required: ['results'],
}
const SUM_SCHEMA = {
  type: 'object',
  properties: {
    summary_md: { type: 'string' },
    key_threads: { type: 'array', items: {
      type: 'object',
      properties: { num: { type: 'integer' }, title: { type: 'string' }, why: { type: 'string' } },
      required: ['num', 'title', 'why'] } },
  },
  required: ['summary_md', 'key_threads'],
}

phase('Reclassify')
if (NB > 0) {
  const cls = []
  for (let b = 0; b < NB; b++) {
    const bb = String(b).padStart(3, '0')
    cls.push(() => agent(
      `Re-classify long TS2068 list threads that may DRIFT (one subject, but the conversation moves topics).\n` +
      `1. Read ${ROOT}/data/topics_def.json (slug, title, def).\n` +
      `2. Read ${ROOT}/data/cls2/dbatch_${bb}.json — each thread has tid, title, count, subjects, and \`samples\` ` +
      `(messages sampled across the whole thread, each with num, pos, from, text).\n` +
      `For EACH thread, over the ENTIRE arc: topics = ALL applicable slugs (a drifted thread gets the opening AND ` +
      `later topics); interest 0/1/2 (a thread that becomes a real technical project/solution is 2); blurb <=18 words ` +
      `capturing any drift; anchors = {topic,num} for topics that BEGIN MID-THREAD (omit for the opening topic).\n` +
      `Write {"results":[...]} to ${ROOT}/data/cls2/out_${bb}.json for every thread, and return it.`,
      { label: `reclass:${bb}`, phase: 'Reclassify', schema: CLS_SCHEMA }))
  }
  await parallel(cls)
}

phase('Resummarize')
const sums = SLUGS.map(slug => () => agent(
  `Write the curated topic summary for "${slug}" in the TS2068 list archive. Read its def in ${ROOT}/data/topics_def.json.\n` +
  `Get its threads (merged base+drift) and read content across each thread's arc:\n` +
  `  cd ${ROOT} && TIDS=$(python3 build/topic_tids.py "${slug}") && python3 build/dump_threads.py "$TIDS"\n` +
  `Write summary_md (2-4 short paragraphs synthesizing what the group figured out; note where a thread drifted INTO ` +
  `this topic) and key_threads (3-8 with the richest message num for THIS topic, title, one-line why). ` +
  `Write JSON to ${ROOT}/data/sum/${slug}.json and return it.`,
  { label: `resummary:${slug}`, phase: 'Resummarize', schema: SUM_SCHEMA }
).then(s => ({ slug, ok: !!(s && s.summary_md) })))
const out = await parallel(sums)
return { reclassified_batches: NB, resummarized: out.filter(x => x && x.ok).length }
