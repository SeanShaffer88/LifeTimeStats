"""Offline tests for manual Journal writing, chapter epilogues and readable exports."""

from pathlib import Path

from lupa import lua51

ROOT = Path(__file__).resolve().parents[1]


def runtime():
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute((ROOT / "tests/harness.lua").read_text(encoding="utf-8"))
    lua.execute("""
        ns = {}
        local make = CreateFrame
        function CreateFrame(kind, name, parent, template)
            local frame = make(kind, name, parent, template)
            frame.testParent, frame.testKind = parent, kind
            function frame:SetChecked(value) self.checked = value and true or false end
            function frame:GetChecked() return self.checked or false end
            function frame:HookScript(event, callback)
                local previous = self.scripts[event]
                self.scripts[event] = function(...)
                    if previous then previous(...) end
                    callback(...)
                end
            end
            function frame:Hide()
                local shown = self.shown
                self.shown = false
                if shown and self.scripts.OnHide then self.scripts.OnHide(self) end
            end
            return frame
        end
        function eq(actual, expected, label)
            assert(actual == expected, label .. ": got " .. tostring(actual) .. ", expected " .. tostring(expected))
        end
        function fire(event, ...)
            local frame = ns.frame
            frame.scripts.OnEvent(frame, event, ...)
        end
    """)
    for name in (ROOT / "LifeTimeStats.toc").read_text(encoding="utf-8").splitlines():
        name = name.strip()
        if name.endswith(".lua"):
            chunk = lua.eval("function(s,n) return assert(loadstring(s,n)) end")(
                (ROOT / name).read_text(encoding="utf-8"), name
            )
            chunk("LifeTimeStats", lua.globals().ns)
    lua.execute("""
        fire("ADDON_LOADED", "LifeTimeStats")
        fire("PLAYER_LOGIN")
        fire("PLAYER_ENTERING_WORLD", true, false)
        NOW = NOW + 10; RunTimers()
    """)
    return lua


CASES = {
    "manual entry identity and counters": r"""
        assert(type(ns.CreateManualJournalEntry) == "function", "manual entry API missing")
        local chapter = assert(ns.CreateJournalChapter("My journey"))
        local before = ns.Serialize(ns.char)
        local entry = assert(ns.CreateManualJournalEntry("First evening\r\nNear\tthe inn", chapter))
        eq(entry.kind, "manual", "manual kind")
        eq(entry.chapter, chapter, "optional chapter")
        eq(entry[2], "First evening\nNear the inn", "line ending and tab normalization")
        eq(ns.Serialize(ns.char), before, "manual writing preserves tracked counters")
        assert(ns.UpdateManualJournalEntry(entry, "Revised evening"))
        eq(entry[2], "Revised evening", "edit manual body")
        assert(ns.DeleteManualJournalEntry(entry))
        eq(ns.UpdateManualJournalEntry(entry, "stale"), false, "deleted reference rejected")
        eq(ns.DeleteManualJournalEntry(entry), false, "repeated deletion rejected")
        local automatic = {time(), "Observed a first", 10, kind="first"}
        ns.char.journal = {automatic}
        eq(ns.UpdateManualJournalEntry(automatic, "changed"), false, "automatic entry edit rejected")
        eq(ns.DeleteManualJournalEntry(automatic), false, "automatic entry delete rejected")
        eq(automatic[2], "Observed a first", "automatic text preserved")
    """,
    "manual text bounds and retained identity": r"""
        assert(type(ns.CreateManualJournalEntry) == "function", "manual entry API missing")
        ns.char.journal = {}
        local exact = assert(ns.CreateManualJournalEntry(string.rep("😀", 500)))
        eq(#exact[2], 2000, "500 four-byte characters accepted")
        local count = #ns.char.journal
        for _, text in ipairs({ "", string.rep("x",501), string.rep("😀",501), "\255", "bad\0text",
            "bad\1text", "|cffff0000red|r", "|Hspell:1|hlink|h" }) do
            eq(ns.CreateManualJournalEntry(text), nil, "invalid manual text rejected")
            eq(#ns.char.journal, count, "invalid write has no entry side effect")
        end
        eq(ns.CreateManualJournalEntry("orphan", "chapter:999999"), nil, "missing chapter rejected")
        local twin = assert(ns.CreateManualJournalEntry("Same time"))
        local second = assert(ns.CreateManualJournalEntry("Second at same time"))
        second[1] = twin[1]
        assert(ns.UpdateManualJournalEntry(twin,"Changed first twin"))
        eq(second[2],"Second at same time","same timestamp keeps distinct entry identity")
        local clone = {twin[1], twin[2], twin[3], kind="manual"}
        eq(ns.UpdateManualJournalEntry(clone, "not retained"), false, "copied row identity rejected")
        for i=1,600 do assert(ns.CreateManualJournalEntry("Entry "..i)) end
        eq(#ns.char.journal, 600, "manual entries share retention cap")
        eq(ns.UpdateManualJournalEntry(exact, "evicted"), false, "evicted reference rejected")
    """,
    "chapter epilogue and full backup": r"""
        assert(type(ns.SetJournalChapterEpilogue) == "function", "chapter epilogue API missing")
        local id = assert(ns.CreateJournalChapter("Our journey"))
        assert(ns.SetJournalChapterEpilogue(id, "EPILOGUE_PRIVATE"))
        eq(ns.JournalChapterSummary(id,ns.char).epilogue, "EPILOGUE_PRIVATE", "summary epilogue")
        eq(ns.SetJournalChapterEpilogue(id, string.rep("x",501)), false, "oversized epilogue rejected")
        eq(ns.JournalChapterSummary(id,ns.char).epilogue, "EPILOGUE_PRIVATE", "failed epilogue preserves previous")
        local entry = assert(ns.CreateManualJournalEntry("MANUAL_BODY",id))
        local snapshot = assert(ns.DeserializeFullBackup(assert(ns.SerializeFullBackup())))
        eq(snapshot.record.chapters[1].epilogue, "EPILOGUE_PRIVATE", "full backup retains epilogue")
        eq(snapshot.record.journal[#snapshot.record.journal].kind, "manual", "full backup retains manual kind")
        local before = ns.char
        snapshot.record.chapters[1].epilogue = "|cffff0000bad|r"
        eq(ns.RestoreFullBackup(snapshot),false,"invalid imported epilogue rejected")
        eq(ns.char,before,"invalid epilogue import keeps active character")
        eq(ns.JournalChapterSummary(id,ns.char).epilogue,"EPILOGUE_PRIVATE","invalid import leaves prose intact")
        local malformed = assert(ns.DeserializeFullBackup(assert(ns.SerializeFullBackup())))
        malformed.record.journal[#malformed.record.journal][2] = string.rep("x",501)
        eq(ns.RestoreFullBackup(malformed),false,"oversized imported manual body rejected")
        assert(ns.SetJournalChapterEpilogue(id,nil))
        eq(ns.JournalChapterSummary(id,ns.char).epilogue, nil, "nil clears epilogue")
        assert(ns.SetJournalChapterEpilogue(id,""))
        assert(ns.SetJournalChapterEpilogue(id,string.rep("😀",500)))
        eq(ns.SetJournalChapterEpilogue(id,string.rep("😀",501)),false,"epilogue Unicode boundary enforced")
        eq(ns.SetJournalChapterEpilogue("chapter:999999","lost"), false, "stale chapter rejected")
    """,
    "export filtering, ordering and privacy": r"""
        assert(type(ns.JournalExport) == "function", "Journal export API missing")
        local id = assert(ns.CreateJournalChapter("Travel *chapter*"))
        assert(ns.SetJournalChapterIntro(id,"INTRO_PRIVATE"))
        assert(ns.SetJournalChapterEpilogue(id,"EPILOGUE_PRIVATE"))
        local early = assert(ns.CreateManualJournalEntry("EARLY_BODY [literal]", id))
        local late = assert(ns.CreateManualJournalEntry("LATE_BODY",id))
        early[1],late[1] = time()-60,time()
        early.note,early.favorite,early.zone = "NOTE_PRIVATE",true,"Durotar"
        local text = assert(ns.JournalExport({chapter=id},"text"))
        assert(text:find("EARLY_BODY",1,true) < text:find("LATE_BODY",1,true), "oldest entry comes first")
        for _, secret in ipairs({"NOTE_PRIVATE","INTRO_PRIVATE","EPILOGUE_PRIVATE"}) do
            assert(not text:find(secret,1,true), "default export omits private prose")
            for topic in pairs(ns.SHARE_TOPICS) do assert(not ns.ShareText(topic):find(secret,1,true), "chat summary omits private prose") end
            assert(not ns.Serialize(ns.char):find(secret,1,true), "stats backup omits private prose")
        end
        local filtered = assert(ns.JournalExport({kind="manual",chapter=id,text="early",zone="duro",favoritesOnly=true},"text"))
        assert(filtered:find("EARLY_BODY",1,true) and not filtered:find("LATE_BODY",1,true), "export intersects every filter")
        local opted = assert(ns.JournalExport({chapter=id},"markdown",true))
        assert(opted:find("\\[literal\\]",1,true),"Markdown punctuation escaped")
        local plainOpted = assert(ns.JournalExport({chapter=id},"text",true))
        for _, secret in ipairs({"NOTE_PRIVATE","INTRO_PRIVATE","EPILOGUE_PRIVATE"}) do assert(plainOpted:find(secret,1,true),"explicit opt-in includes prose") end
        local truthy = assert(ns.JournalExport({chapter=id},"text",1))
        assert(not truthy:find("NOTE_PRIVATE",1,true), "notes require literal true")
        eq(ns.JournalExport({},"html"), nil, "unsupported format rejected")
        local empty = assert(ns.JournalExport({text="no matching journal text"},"text"))
        assert(not empty:find("EARLY_BODY",1,true), "empty export has no unmatched entries")
        assert(#empty > 0 and #opted <= 2097152, "exports are bounded and empty state is honest")
    """,
    "adversarial writing and metadata preservation": r"""
        local chapter = assert(ns.CreateJournalChapter("Retained chapter"))
        local entry = assert(ns.CreateManualJournalEntry("Original", chapter))
        entry.note, entry.favorite = "Retained private note", true
        local stamp, level, zone, session = entry[1], entry[3], entry.zone, entry.session
        local before = ns.Serialize(ns.char)
        for _, text in ipairs({"\192\175", "\237\160\128", "\244\144\128\128", "\226\130", "\128", "text\127"}) do
            eq(ns.UpdateManualJournalEntry(entry,text),false,"invalid UTF-8/control edit rejected")
            eq(entry[2],"Original","failed edit preserves body")
        end
        assert(ns.UpdateManualJournalEntry(entry,"Revised"))
        eq(entry[1],stamp,"edit preserves date"); eq(entry[3],level,"edit preserves level")
        eq(entry.zone,zone,"edit preserves event zone"); eq(entry.session,session,"edit preserves session")
        eq(entry.chapter,chapter,"edit preserves chapter"); eq(entry.note,"Retained private note","edit preserves note")
        eq(entry.favorite,true,"edit preserves favorite"); eq(ns.Serialize(ns.char),before,"edit leaves statistics unchanged")
        local original = ns.char
        ns.char = ns.NewCharRecord()
        eq(ns.UpdateManualJournalEntry(entry,"Wrong character"),false,"foreign character edit rejected")
        eq(ns.DeleteManualJournalEntry(entry),false,"foreign character delete rejected")
        ns.char = original
        assert(ns.SetJournalChapterIntro(chapter,"Legacy |cffff0000intro|r"))
        local legacy = assert(ns.DeserializeFullBackup(assert(ns.SerializeFullBackup())))
        eq(legacy.record.chapters[1].intro,"Legacy |cffff0000intro|r","existing introduction format preserved")
        eq(ns.SetJournalChapterEpilogue(chapter,"new |cffff0000text|r"),false,"new epilogue rejects markup")
    """,
    "export metadata and size limit": r"""
        local first = assert(ns.CreateJournalChapter("Chapter Alpha"))
        local second = assert(ns.CreateJournalChapter("Chapter Beta"))
        assert(ns.SetJournalChapterIntro(first,"PRIVATE_ALPHA_INTRO"))
        assert(ns.SetJournalChapterEpilogue(second,"PRIVATE_BETA_ENDING"))
        assert(ns.CreateManualJournalEntry("Written alpha", first))
        assert(ns.CreateManualJournalEntry("Written beta", second))
        local exported = assert(ns.JournalExport({},"text",true))
        assert(exported:find("Chapter Alpha",1,true) and exported:find("Chapter Beta",1,true),"all-chapter export retains entry chapter names")
        assert(exported:lower():find("manual",1,true),"export retains entry type")
        assert(not exported:find("PRIVATE_ALPHA_INTRO",1,true) and not exported:find("PRIVATE_BETA_ENDING",1,true),"all-chapter export never adds unselected prose")
        for _, flag in ipairs({1,"true",{}}) do
            local text = assert(ns.JournalExport({chapter=first},"text",flag))
            assert(not text:find("PRIVATE_ALPHA_INTRO",1,true),"truthy values do not opt into chapter prose")
        end
        ns.char.journal = {}
        for i=1,600 do ns.char.journal[i]={time(),string.rep("X",4096),10,kind="first"} end
        local body = ns.char.journal[1][2]
        local text, why = ns.JournalExport({},"text")
        eq(text,nil,"oversized export fails without partial output")
        assert(type(why)=="string" and why:find("2 MiB",1,true),"oversized export explains narrowing filters")
        eq(#ns.char.journal,600,"oversized export preserves entries")
        eq(ns.char.journal[1][2],body,"oversized export preserves prose")
    """,
    "manual editor and export UI privacy": r"""
        local function click(frame) assert(frame,"click target exists"); frame:GetScript("OnClick")(frame) end
        local function button(text)
            for i=#frames,1,-1 do
                local label=rawget(frames[i],"text")
                if type(label)=="table" and label:GetText()==text then return frames[i] end
            end
        end
        local id=assert(ns.CreateJournalChapter("UI chapter"))
        ns.char.journal={}
        ns.OpenPage("journal")
        assert(ns.ShowManualJournalEntry())
        local editor=assert(ns.manualJournalEditor)
        editor.edit:SetText("Unsaved draft"); click(editor.cancel)
        eq(#ns.char.journal,0,"cancel new entry writes nothing")
        assert(ns.ShowManualJournalEntry())
        editor.edit:SetText(string.rep("x",501)); click(editor.save)
        eq(editor:IsShown(),true,"invalid save retains editor")
        eq(editor.edit:GetText(),string.rep("x",501),"invalid save retains draft")
        editor.edit:SetText("A written entry"); click(editor.save)
        local entry=assert(ns.char.journal[1])
        eq(entry[2],"A written entry","save creates manual entry")
        assert(ns.SetJournalChapter(entry,id)); assert(ns.SetJournalNote(entry,"UI_PRIVATE_NOTE"))
        assert(ns.SetJournalChapterIntro(id,"UI_PRIVATE_INTRO"))
        assert(ns.ShowManualJournalEntry(entry)); click(editor.remove)
        eq(#ns.char.journal,1,"first Remove click does not delete")
        click(editor.cancelRemove); eq(#ns.char.journal,1,"Keep entry cancels deletion")
        click(editor.remove); click(editor.confirmRemove)
        eq(#ns.char.journal,0,"explicit confirmation deletes")
        entry=assert(ns.CreateManualJournalEntry("Exportable",id)); assert(ns.SetJournalNote(entry,"UI_PRIVATE_NOTE"))
        local filters={chapter=id,text="Exportable"}
        ns.ShowJournalExport(filters)
        local dialog=assert(ns.journalExportDialog)
        assert(not dialog.text:GetText():find("UI_PRIVATE_NOTE",1,true),"copy dialog defaults private prose off")
        filters.text="does not match"
        dialog.includeNotes:SetChecked(true); click(dialog.includeNotes)
        assert(dialog.text:GetText():find("UI_PRIVATE_NOTE",1,true),"explicit checkbox opts in and retains captured filters")
        assert(dialog.text:GetText():find("UI_PRIVATE_INTRO",1,true),"selected chapter intro included only after opt in")
        dialog:Hide(); ns.ShowJournalExport({chapter=id})
        eq(dialog.includeNotes:GetChecked(),false,"reopen resets privacy checkbox")
        assert(not dialog.text:GetText():find("UI_PRIVATE_NOTE",1,true),"reopen excludes private prose")
        dialog:Hide()
        click(button("Chapters…"))
        local chapterRow
        for _, frame in ipairs(frames) do
            local data=rawget(frame,"data")
            if type(data)=="table" and data.id==id then chapterRow=frame end
        end
        click(chapterRow); click(button("Chapter page"))
        local page=assert(ns.journalChapterPage)
        page.edit:SetText("Unsaved introduction")
        click(page.modes.buttons[2])
        eq(page.edit:GetText(),"Unsaved introduction","mode switch retains unsaved draft")
        click(page.save); click(page.modes.buttons[2])
        page.edit:SetText("Saved ending"); click(page.save)
        eq(ns.JournalChapterSummary(id).epilogue,"Saved ending","chapter editor saves epilogue mode")
    """,
}

failures = []
for name, case in CASES.items():
    try:
        runtime().execute(case)
        print(f"PASS {name}")
    except Exception as exc:
        failures.append(name)
        print(f"FAIL {name}: {exc}")
if failures:
    raise SystemExit(f"JOURNAL WRITING FAIL: {len(failures)} of {len(CASES)} cases")
print(f"JOURNAL WRITING PASS: {len(CASES)} cases")
