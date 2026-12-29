import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
/** JSON maydonlar uchun qulay tahrirlagichlar: xodim JSON yozmaydi. */
import { ArrowDown, ArrowUp, Code2, Plus, Trash2 } from 'lucide-react';
import { useId, useState } from 'react';
import { Button } from '../ui/kit';
const list = (value) => (Array.isArray(value) ? value : []);
const obj = (value) => (value && typeof value === 'object' && !Array.isArray(value) ? value : {});
const text = (value) => (typeof value === 'string' ? value : '');
const splitWords = (value) => value.split(',').map((w) => w.trim()).filter(Boolean);
function Labeled({ label, children, hint }) {
    const id = useId();
    return (_jsxs("div", { children: [_jsx("label", { htmlFor: id, className: "mb-1 block text-theme-xs font-medium", children: label }), children(id), hint && _jsx("p", { className: "muted mt-1 text-theme-xs", children: hint })] }));
}
/** "goes, went" kabi vergul bilan yoziladigan ro'yxat: yozish paytida vergul yo'qolib qolmasligi uchun matn alohida. */
function WordsInput({ id, value, onChange, disabled }) {
    const [draft, setDraft] = useState(() => list(value).join(', '));
    return (_jsx("input", { id: id, className: "input", value: draft, disabled: disabled, onChange: (e) => { setDraft(e.target.value); onChange(splitWords(e.target.value)); } }));
}
function useRows(value, onChange) {
    const rows = list(value);
    return {
        rows,
        set: (i, row) => onChange(rows.map((r, n) => (n === i ? row : r))),
        add: (row) => onChange([...rows, row]),
        remove: (i) => onChange(rows.filter((_, n) => n !== i)),
        move: (i, by) => {
            const next = [...rows];
            [next[i], next[i + by]] = [next[i + by], next[i]];
            onChange(next);
        },
    };
}
export function StringList({ value, onChange, disabled }) {
    const { rows, set, add, remove, move } = useRows(value, onChange);
    return (_jsxs("div", { className: "space-y-2", children: [rows.map((row, i) => (_jsxs("div", { className: "flex items-center gap-1", children: [_jsx("input", { className: "input", "aria-label": `${i + 1}-band`, value: text(row), disabled: disabled, onChange: (e) => set(i, e.target.value) }), !disabled && (_jsxs(_Fragment, { children: [_jsx(Button, { variant: "ghost", size: "icon", "aria-label": "Yuqoriga", disabled: i === 0, onClick: () => move(i, -1), children: _jsx(ArrowUp, { className: "size-4" }) }), _jsx(Button, { variant: "ghost", size: "icon", "aria-label": "Pastga", disabled: i === rows.length - 1, onClick: () => move(i, 1), children: _jsx(ArrowDown, { className: "size-4" }) }), _jsx(Button, { variant: "ghost", size: "icon", "aria-label": "O\u2018chirish", onClick: () => remove(i), children: _jsx(Trash2, { className: "size-4" }) })] }))] }, i))), !disabled && _jsxs(Button, { variant: "outline", size: "sm", onClick: () => add(''), children: [_jsx(Plus, { className: "size-4" }), " Qo\u2018shish"] })] }));
}
function Block({ title, onRemove, children }) {
    return (_jsxs("fieldset", { className: "rounded-xl border border-gray-200 p-4 dark:border-gray-700", children: [_jsxs("div", { className: "mb-3 flex items-center justify-between", children: [_jsx("span", { className: "heading text-theme-sm font-medium", children: title }), onRemove && _jsx(Button, { variant: "ghost", size: "icon", "aria-label": `${title}ni o‘chirish`, onClick: onRemove, children: _jsx(Trash2, { className: "size-4" }) })] }), _jsx("div", { className: "grid gap-3 sm:grid-cols-2", children: children })] }));
}
export function Examples({ value, onChange, disabled }) {
    const { rows, set, add, remove } = useRows(value, onChange);
    return (_jsxs("div", { className: "space-y-3", children: [rows.map((row, i) => (_jsxs(Block, { title: `${i + 1}-misol`, onRemove: disabled ? undefined : () => remove(i), children: [_jsx("div", { className: "sm:col-span-2", children: _jsx(Labeled, { label: "Gap (inglizcha)", children: (id) => _jsx("input", { id: id, className: "input", value: text(row.text), disabled: disabled, onChange: (e) => set(i, { ...row, text: e.target.value }) }) }) }), _jsx(Labeled, { label: "Ajratiladigan so\u2018z", children: (id) => _jsx("input", { id: id, className: "input", value: text(row.highlight), disabled: disabled, onChange: (e) => set(i, { ...row, highlight: e.target.value }) }) }), _jsx(Labeled, { label: "Tarjima", children: (id) => _jsx("input", { id: id, className: "input", value: text(row.translation_uz), disabled: disabled, onChange: (e) => set(i, { ...row, translation_uz: e.target.value }) }) })] }, i))), !disabled && _jsxs(Button, { variant: "outline", size: "sm", onClick: () => add({ text: '', highlight: '', translation_uz: '' }), children: [_jsx(Plus, { className: "size-4" }), " Misol qo\u2018shish"] })] }));
}
const FILL_GAP = [
    ['before', 'Bo‘sh joydan oldingi matn'], ['after', 'Bo‘sh joydan keyingi matn'],
    ['full_sentence', 'To‘liq to‘g‘ri gap', true], ['hint_uz', 'Yordam (ishora)', true],
    ['correct_feedback_uz', 'To‘g‘ri javobdagi izoh', true], ['wrong_feedback_uz', 'Noto‘g‘ri javobdagi izoh', true],
    ['reveal_title_uz', 'Javob ko‘rsatilgandagi sarlavha'], ['reveal_explanation_uz', 'Javob tushuntirishi', true],
];
export function emptyQuestion(taskType) {
    if (taskType !== 'fill_gaps')
        return { prompt: '', options: ['', '', '', ''], correct_index: 0, explanation_uz: '' };
    return {
        ...Object.fromEntries(FILL_GAP.map(([name]) => [name, ''])),
        topic_tag: '', accepted_answers: [], full_sentence_bold: [], match: 'case_insensitive_trim',
    };
}
export function Question({ value, onChange, disabled, context }) {
    const content = obj(value);
    const fillGap = 'accepted_answers' in content || 'before' in content || (!('options' in content) && context.taskType === 'fill_gaps');
    const set = (name, next) => onChange({ ...content, [name]: next });
    const radio = useId();
    if (fillGap) {
        return (_jsxs("div", { className: "grid gap-4 sm:grid-cols-2", children: [_jsxs("p", { className: "rounded-lg bg-gray-50 px-4 py-3 sm:col-span-2 dark:bg-white/5", children: [text(content.before), _jsx("b", { className: "mx-1 rounded bg-brand-50 px-2 py-0.5 text-brand-600 dark:bg-brand-500/15 dark:text-brand-300", children: text(list(content.accepted_answers)[0]) || '___' }), text(content.after)] }), _jsx(Labeled, { label: "Qabul qilinadigan javoblar", hint: "Bir nechta bo\u2018lsa vergul bilan ajrating.", children: (id) => _jsx(WordsInput, { id: id, value: content.accepted_answers, disabled: disabled, onChange: (v) => set('accepted_answers', v) }) }), _jsx(Labeled, { label: "To\u2018liq gapda ajratiladigan so\u2018zlar", hint: "Vergul bilan.", children: (id) => _jsx(WordsInput, { id: id, value: content.full_sentence_bold, disabled: disabled, onChange: (v) => set('full_sentence_bold', v) }) }), FILL_GAP.map(([name, label, wide]) => (_jsx("div", { className: wide ? 'sm:col-span-2' : '', children: _jsx(Labeled, { label: label, children: (id) => _jsx("input", { id: id, className: "input", value: text(content[name]), disabled: disabled, onChange: (e) => set(name, e.target.value) }) }) }, name))), _jsx(Labeled, { label: "Mavzu belgisi (ixtiyoriy)", children: (id) => _jsx("input", { id: id, className: "input", value: text(content.topic_tag), disabled: disabled, onChange: (e) => set('topic_tag', e.target.value) }) })] }));
    }
    const options = list(content.options);
    const correct = Number(content.correct_index ?? 0);
    return (_jsxs("div", { className: "space-y-4", children: [_jsx(Labeled, { label: "Savol", children: (id) => _jsx("textarea", { id: id, rows: 2, className: "input", value: text(content.prompt), disabled: disabled, onChange: (e) => set('prompt', e.target.value) }) }), _jsxs("fieldset", { children: [_jsx("legend", { className: "mb-2 text-theme-xs font-medium", children: "Variantlar \u2014 to\u2018g\u2018risini belgilang" }), _jsx("div", { className: "space-y-2", children: options.map((option, i) => (_jsxs("div", { className: "flex items-center gap-2", children: [_jsx("input", { type: "radio", name: radio, className: "size-4 accent-brand-500", "aria-label": `${String.fromCharCode(65 + i)} to‘g‘ri javob`, checked: correct === i, disabled: disabled, onChange: () => set('correct_index', i) }), _jsx("span", { className: "muted w-4 text-center font-medium", children: String.fromCharCode(65 + i) }), _jsx("input", { className: "input", "aria-label": `${String.fromCharCode(65 + i)} variant`, value: option, disabled: disabled, onChange: (e) => set('options', options.map((o, n) => (n === i ? e.target.value : o))) }), !disabled && options.length > 2 && (_jsx(Button, { variant: "ghost", size: "icon", "aria-label": "Variantni o\u2018chirish", onClick: () => onChange({ ...content, options: options.filter((_, n) => n !== i), correct_index: correct > i ? correct - 1 : correct === i ? 0 : correct }), children: _jsx(Trash2, { className: "size-4" }) }))] }, i))) }), !disabled && options.length < 6 && _jsxs(Button, { variant: "outline", size: "sm", className: "mt-2", onClick: () => set('options', [...options, '']), children: [_jsx(Plus, { className: "size-4" }), " Variant"] })] }), _jsx(Labeled, { label: "Izoh (javobdan keyin)", children: (id) => _jsx("textarea", { id: id, rows: 2, className: "input", value: text(content.explanation_uz), disabled: disabled, onChange: (e) => set('explanation_uz', e.target.value) }) })] }));
}
export function Notes({ value, onChange, disabled }) {
    const notes = obj(value);
    const update = (part, rows) => {
        const next = { ...notes, [part]: rows };
        onChange(list(next.rules).length || list(next.examples).length ? next : {});
    };
    const rules = useRows(notes.rules, (v) => update('rules', v));
    const examples = useRows(notes.examples, (v) => update('examples', v));
    return (_jsxs("div", { className: "space-y-5", children: [_jsxs("div", { className: "space-y-3", children: [_jsx("p", { className: "heading font-medium", children: "Qoidalar" }), rules.rows.map((rule, i) => {
                        const example = obj(rule.example);
                        // Misol bo'sh qoldirilsa "example" umuman yuborilmaydi (server bo'sh misolni qabul qilmaydi)
                        const setExample = (next) => {
                            const { example: _, ...rest } = rule;
                            rules.set(i, text(next.text) ? { ...rest, example: { ...next, bold: list(next.bold) } } : rest);
                        };
                        return (_jsxs(Block, { title: `${i + 1}-qoida`, onRemove: disabled ? undefined : () => rules.remove(i), children: [_jsx(Labeled, { label: "Kim / nima", children: (id) => _jsx("input", { id: id, className: "input", value: text(rule.label), disabled: disabled, onChange: (e) => rules.set(i, { ...rule, label: e.target.value }) }) }), _jsx(Labeled, { label: "Qoida", children: (id) => _jsx("input", { id: id, className: "input", value: text(rule.rule_uz), disabled: disabled, onChange: (e) => rules.set(i, { ...rule, rule_uz: e.target.value }) }) }), _jsx(Labeled, { label: "Ajratiladigan qismi (ixtiyoriy)", children: (id) => _jsx("input", { id: id, className: "input", value: text(rule.accent), disabled: disabled, onChange: (e) => {
                                            const { accent: _, ...rest } = rule;
                                            rules.set(i, e.target.value ? { ...rest, accent: e.target.value } : rest);
                                        } }) }), _jsx(Labeled, { label: "Misol gap (ixtiyoriy)", children: (id) => _jsx("input", { id: id, className: "input", value: text(example.text), disabled: disabled, onChange: (e) => setExample({ ...example, text: e.target.value }) }) }), text(example.text) && (_jsx(Labeled, { label: "Misolda ajratiladigan so\u2018zlar", hint: "Vergul bilan.", children: (id) => _jsx(WordsInput, { id: id, value: example.bold, disabled: disabled, onChange: (bold) => setExample({ ...example, bold }) }) }))] }, i));
                    }), !disabled && _jsxs(Button, { variant: "outline", size: "sm", onClick: () => rules.add({ label: '', rule_uz: '' }), children: [_jsx(Plus, { className: "size-4" }), " Qoida qo\u2018shish"] })] }), _jsxs("div", { className: "space-y-3", children: [_jsx("p", { className: "heading font-medium", children: "Misollar" }), examples.rows.map((example, i) => {
                        const sentence = text(example.text);
                        const tokens = list(example.tokens);
                        // So'zlar matndagi o'rni bilan saqlanadi: gap yoki so'z o'zgarsa o'rinlar qayta topiladi
                        const tokenize = (next, words) => words.flatMap((word) => {
                            const start = next.toLowerCase().indexOf(word.toLowerCase());
                            if (start < 0)
                                return [];
                            const old = tokens.find((t) => t.text.toLowerCase() === word.toLowerCase());
                            return [{ start, end: start + word.length, text: next.slice(start, start + word.length), sense_id: old?.sense_id ?? null }];
                        });
                        return (_jsxs(Block, { title: `${i + 1}-misol`, onRemove: disabled ? undefined : () => examples.remove(i), children: [_jsx("div", { className: "sm:col-span-2", children: _jsx(Labeled, { label: "Gap", children: (id) => _jsx("input", { id: id, className: "input", value: sentence, disabled: disabled, onChange: (e) => examples.set(i, { ...example, text: e.target.value, tokens: tokenize(e.target.value, tokens.map((t) => t.text)) }) }) }) }), _jsx("div", { className: "sm:col-span-2", children: _jsx(Labeled, { label: "Bosiladigan so\u2018zlar", hint: "Vergul bilan. Gapda uchramagan so\u2018z saqlanmaydi.", children: (id) => _jsx(WordsInput, { id: id, value: tokens.map((t) => t.text), disabled: disabled, onChange: (words) => examples.set(i, { ...example, tokens: tokenize(sentence, words) }) }) }) })] }, i));
                    }), !disabled && _jsxs(Button, { variant: "outline", size: "sm", onClick: () => examples.add({ text: '', tokens: [] }), children: [_jsx(Plus, { className: "size-4" }), " Misol qo\u2018shish"] })] })] }));
}
export function JsonEditor({ value, onChange, disabled }) {
    const [draft, setDraft] = useState(() => JSON.stringify(value ?? null, null, 2));
    const [bad, setBad] = useState(false);
    return (_jsxs("div", { children: [_jsx("textarea", { rows: 12, spellCheck: false, "aria-label": "JSON", "aria-invalid": bad, className: "input font-mono text-theme-xs", value: draft, disabled: disabled, onChange: (e) => {
                    setDraft(e.target.value);
                    try {
                        onChange(JSON.parse(e.target.value));
                        setBad(false);
                    }
                    catch {
                        setBad(true);
                    }
                } }), bad && _jsx("p", { className: "mt-1 text-theme-xs text-error-600 dark:text-error-300", children: "JSON noto\u2018g\u2018ri yozilgan \u2014 oxirgi to\u2018g\u2018ri holati saqlanadi." })] }));
}
const WIDGETS = {
    string_list: StringList, examples: Examples, question: Question, notes: Notes,
};
export function JsonField({ widget, ...props }) {
    const [raw, setRaw] = useState(false);
    const Friendly = widget ? WIDGETS[widget] : undefined;
    if (!Friendly)
        return _jsx(JsonEditor, { ...props });
    return (_jsxs("div", { children: [raw ? _jsx(JsonEditor, { ...props }) : _jsx(Friendly, { ...props }), _jsxs("button", { type: "button", onClick: () => setRaw(!raw), className: "muted mt-2 inline-flex items-center gap-1 text-theme-xs hover:text-brand-500", children: [_jsx(Code2, { className: "size-3.5" }), " ", raw ? 'Oddiy ko‘rinish' : 'JSON ko‘rinishi'] })] }));
}
