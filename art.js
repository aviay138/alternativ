// ציור מכחול לכל נושא ולכל תחושה: art/i/<שם>.webp. לנושא חדש מוסיפים קובץ ואת שמו לרשימה.
const ARTS=new Set('herbs points kitchen meals make lab practice soul map cacao dance roots rambam know healers remind life body what track sheet method safety feelings headache migraine eyes cold allergy cough throat neck nausea bloating ibs constipation heartburn back period knee legs cramps skin insomnia stress anxiety lowmood fatigue focus'.split(' '));
const ART=(id,cls='')=>ARTS.has(id)?`<img class="art ${cls}" src="art/i/${id}.webp" width="220" height="220" alt="" loading="lazy">`:'';
