
import { create } from 'zustand';
import { Timeline, TimelineState } from '@/lib/api';

interface Store {
  currentTimelineId: string | null;
  currentTimeline: Timeline | null;
  timelineStates: TimelineState[];
  loading: boolean;
  setCurrentTimelineId: (id: string | null) =&gt; void;
  setCurrentTimeline: (timeline: Timeline | null) =&gt; void;
  setTimelineStates: (states: TimelineState[]) =&gt; void;
  setLoading: (loading: boolean) =&gt; void;
}

export const useStore = create&lt;Store&gt;((set) =&gt; ({
  currentTimelineId: null,
  currentTimeline: null,
  timelineStates: [],
  loading: false,
  setCurrentTimelineId: (id) =&gt; set({ currentTimelineId: id }),
  setCurrentTimeline: (timeline) =&gt; set({ currentTimeline: timeline }),
  setTimelineStates: (states) =&gt; set({ timelineStates: states }),
  setLoading: (loading) =&gt; set({ loading }),
}));
