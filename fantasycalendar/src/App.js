import React from 'react';
import Calendar from './components/Calendar.js';

function App({ calendarId, displayConfigId, displayUnitId, displaySubUnitId, displayIteration, useHistory }) {
    return (
        <div>
            <Calendar
                calendarId={calendarId}
                displayConfigId={displayConfigId}
                displayUnitId={displayUnitId}
                displaySubUnitId={displaySubUnitId}
                displayIteration={displayIteration}
                useHistory={useHistory}
            />
        </div>
    )
}

export default App