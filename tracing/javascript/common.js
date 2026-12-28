// One OpenAI call with a marker word in the prompt. BASE is the fake server, OFF=1 means "use the tool's off switch".
const B = process.env.BASE, OFF = process.env.OFF === '1';
const call = (c) => c.chat.completions.create({ model: 'gpt-4o', messages: [{ role: 'user', content: 'PROMPT-MARKER-42' }] });
const KW = { baseURL: B + '/v1', apiKey: 'k' };
setTimeout(() => process.exit(9), 60000).unref();
module.exports = { B, OFF, call, KW };
