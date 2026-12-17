package cc.edupulse.app;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.widget.RemoteViews;

public class EduPulseRoadmapWidget extends AppWidgetProvider {
  static final String PREFS = "edupulse_roadmap_widget";

  static void update(Context c, AppWidgetManager manager, int id) {
    SharedPreferences p = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.edupulse_roadmap_widget);
    int completed = p.getInt("completed", 0);
    boolean connected = p.getBoolean("connected", false);
    v.setTextViewText(R.id.roadmap_count, connected ? completed + " / 25" : "-- / 25");
    v.setProgressBar(R.id.roadmap_bar, 25, completed, false);
    v.setTextViewText(R.id.roadmap_next, !connected ? "Open the 650 Project to connect your roadmap"
      : completed == 25 ? "Every milestone complete. Brilliant work!" : p.getString("title", "Next test"));
    v.setTextViewText(R.id.roadmap_ready, !connected ? "YOUR NEXT MILESTONE"
      : completed == 25 ? "JOURNEY COMPLETE" : p.getInt("readiness", 0) + "% READY FOR NEXT TEST");
    Intent launch = c.getPackageManager().getLaunchIntentForPackage(c.getPackageName());
    if (launch != null) {
      PendingIntent open = PendingIntent.getActivity(c, id + 20000, launch,
        PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
      v.setOnClickPendingIntent(R.id.roadmap_open, open);
      v.setOnClickPendingIntent(R.id.roadmap_next, open);
    }
    manager.updateAppWidget(id, v);
  }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
    for (int id : ids) update(c, m, id);
  }
}
