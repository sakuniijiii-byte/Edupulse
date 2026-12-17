package cc.edupulse.app;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.widget.RemoteViews;

/** Quick question counter shared with the daily checklist, not with in-app practice history. */
public class EduPulseQuestionsWidget extends AppWidgetProvider {
  static final String ACTION = "cc.edupulse.app.QUESTIONS_ACTION";
  private static final String EXTRA = "amount";

  static void update(Context c, AppWidgetManager manager, int id) {
    SharedPreferences p = EduPulseDailyWidget.todayPrefs(c);
    int count = Math.min(500, Math.max(0, p.getInt("mcqs", 0)));
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.edupulse_questions_widget);
    v.setTextViewText(R.id.questions_count, String.valueOf(count));
    v.setTextViewText(R.id.questions_remaining, count == 500 ? "Goal reached. Nice work!" : (500 - count) + " to daily target");
    v.setProgressBar(R.id.questions_bar, 500, count, false);
    for (int amount : new int[]{10, 25}) {
      Intent i = new Intent(c, EduPulseQuestionsWidget.class).setAction(ACTION);
      i.putExtra(EXTRA, amount);
      i.setData(android.net.Uri.parse("edupulse-questions://" + id + "/" + amount));
      PendingIntent tap = PendingIntent.getBroadcast(c, id * 3 + amount, i,
        PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
      v.setOnClickPendingIntent(amount == 10 ? R.id.questions_plus10 : R.id.questions_plus25, tap);
    }
    Intent launch = c.getPackageManager().getLaunchIntentForPackage(c.getPackageName());
    if (launch != null) v.setOnClickPendingIntent(R.id.questions_open,
      PendingIntent.getActivity(c, id + 30000, launch, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    manager.updateAppWidget(id, v);
  }

  static void refresh(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c);
    int[] ids = m.getAppWidgetIds(new ComponentName(c, EduPulseQuestionsWidget.class));
    for (int id : ids) update(c, m, id);
  }

  @Override public void onReceive(Context c, Intent intent) {
    super.onReceive(c, intent);
    if (!ACTION.equals(intent.getAction())) return;
    int amount = intent.getIntExtra(EXTRA, 0);
    if (amount != 10 && amount != 25) return;
    SharedPreferences p = EduPulseDailyWidget.todayPrefs(c);
    p.edit().putInt("mcqs", Math.min(500, p.getInt("mcqs", 0) + amount)).apply();
    refresh(c);
    EduPulseDailyWidget.refresh(c);
  }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
    for (int id : ids) update(c, m, id);
  }
}
